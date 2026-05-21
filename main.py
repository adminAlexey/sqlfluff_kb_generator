#!/usr/bin/env python3
"""
SQLFluff -> Markdown KB
"""

import argparse
import html
import json
import logging
import re
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, List, Optional, Union, cast
from urllib.parse import urljoin
from packaging import version

import requests
from bs4 import BeautifulSoup, NavigableString, Tag
from tqdm import tqdm

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# Constants
BASE_URL = (
    "https://docs.sqlfluff.com/en/stable/reference/rules.html"
)
BASE_DOCS = "https://docs.sqlfluff.com/en"
OUTPUT_BASE_DIR = Path("knowledge-base/sqlfluff-rules")
REQUEST_TIMEOUT = 30
VERSION_MARKER_START = "<!-- SQLFLUFF_VERSION_START -->"
VERSION_MARKER_END = "<!-- SQLFLUFF_VERSION_END -->"
README_PATH = Path("Readme.md")


@dataclass
class SQLFluffRule:
    rule_code: str
    rule_name: str
    category: str = "sqlfluff"
    tags: List[str] = field(default_factory=lambda: ["SQL"])
    related: List[str] = field(default_factory=list)
    source: str = BASE_URL
    link: str = ""
    content_md: str = ""

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return asdict(self)

    def to_markdown(self) -> str:
        """Generates Markdown with frontmatter"""
        rule_id = f"sqlfluff-{self.rule_code}"

        yaml_lines = [
            "---",
            f"id: {rule_id}",
            f'rule_code: "{self.rule_code}"',
            f'rule_name: "{self.rule_name}"',
            f'category: "{self.category}"',
            'tags: ["sql"]',
            "related: []",
            f'source: "{self.source}"',
            f'link: "{self.link}"',
            "---",
            "",
        ]

        return "\n".join(yaml_lines) + self.content_md


def _handle_text(element: NavigableString) -> str:
    """Handle plain text nodes."""
    return html.unescape(str(element))


def _handle_heading(element: Tag, _base_url: str) -> str:
    """Handle h1-h6 tags."""
    level = int(element.name[1])
    # Remove headerlink anchors
    for anchor in element.find_all("a", class_="headerlink"):
        anchor.decompose()
    text = element.get_text(strip=True)
    return f"\n{'#' * level} {text}\n\n"


def _handle_paragraph(element: Tag, base_url: str) -> str:
    """Handle <p> tags."""
    inner = "".join(
        html_to_markdown(cast(Union[Tag, NavigableString], child), base_url)
        for child in element.children
    )
    inner = inner.strip()
    return f"{inner}\n\n" if inner else ""


def _handle_code_block(element: Tag, _base_url: str) -> str:
    """Handle <pre> blocks with optional <code> child."""
    code = element.find("code")
    if code:
        raw_classes = code.get("class")
        # Type narrowing for BS4 class attribute
        if isinstance(raw_classes, str):
            classes = [raw_classes]
        elif raw_classes:
            classes = list(raw_classes)
        else:
            classes = []
        lang = "sql" if any("sql" in c for c in classes) else ""
        code_text = code.get_text()
    else:
        lang = ""
        code_text = element.get_text()
    return f"\n```{lang}\n{code_text.strip()}\n```\n\n"


def _handle_list(element: Tag, base_url: str) -> str:
    """Handle <ul> and <ol> lists."""
    items = []
    for i, li in enumerate(element.find_all("li", recursive=False), 1):
        inner = html_to_markdown(li, base_url).strip()
        prefix = "- " if element.name == "ul" else f"{i}. "
        items.append(f"{prefix}{inner}")
    return "\n" + "\n".join(items) + "\n\n"


def _handle_table(element: Tag, _base_url: str) -> str:
    """Handle <table> tags."""
    rows = []
    for tr in element.find_all("tr"):
        cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
        if cells:
            rows.append("| " + " | ".join(cells) + " |")
    if not rows:
        return ""
    separator = "| " + " | ".join(["---"] * len(rows[0].split("|")[1:-1])) + " |"
    result = [rows[0], separator] + rows[1:]
    return "\n" + "\n".join(result) + "\n\n"


def _handle_definition_list(element: Tag, _base_url: str) -> str:
    """Handle <dl> definition lists."""
    parts = []
    for dt in element.find_all("dt"):
        term = dt.get_text(strip=True)
        dd = dt.find_next_sibling("dd")
        desc = dd.get_text(strip=True) if dd else ""
        parts.append(f"**{term}**\n: {desc}")
    return "\n".join(parts) + "\n\n"


def _handle_horizontal_rule(_element: Tag, _base_url: str) -> str:
    """Handle <hr> tags."""
    return "\n---\n\n"


def _handle_blockquote(element: Tag, base_url: str) -> str:
    """Handle <blockquote> tags."""
    inner = "".join(
        html_to_markdown(cast(Union[Tag, NavigableString], c), base_url)
        for c in element.children
    )
    quoted = "\n".join(f"> {line}" for line in inner.strip().split("\n"))
    return f"\n{quoted}\n\n"


def _handle_inline_formatting(element: Tag, base_url: str) -> str:
    """Handle <strong>, <b>, <em>, <i> tags."""
    tag_name = element.name.lower()
    wrapper = "**" if tag_name in ("strong", "b") else "*"
    inner = "".join(
        html_to_markdown(cast(Union[Tag, NavigableString], c), base_url)
        for c in element.children
    )
    return f"{wrapper}{inner.strip()}{wrapper}"


def _handle_inline_code(element: Tag, _base_url: str) -> str:
    """Handle inline <code> tags (not inside <pre>)."""
    if element.parent and element.parent.name == "pre":
        return element.get_text()
    text = element.get_text()
    return f"`{text.strip()}`"


def _handle_span(element: Tag, base_url: str) -> str:
    """Handle <span class='pre'> tags."""
    if "pre" in (element.get("class") or []):
        return f"`{element.get_text()}`"
    # Fallback: process children
    return "".join(
        html_to_markdown(cast(Union[Tag, NavigableString], c), base_url)
        for c in element.children
    )


def _handle_link(element: Tag, base_url: str) -> str:
    """Handle <a> tags."""
    text = element.get_text(strip=True)
    href = element.get("href")
    # Type narrowing for href attribute
    if not isinstance(href, str) or not href or href.startswith("#"):
        return text

    href = re.sub(r'^.*?(?=/[a-z0-9_\-]+\.html)', '', href, flags=re.IGNORECASE)
    href = href.strip()

    if href.startswith("#") or not href.startswith(("/", "http")):
        return text

    if base_url and not href.startswith("https://"):
        href = urljoin(base_url, href)
    return f"[{text}]({href})"


def _handle_image(element: Tag, _base_url: str) -> str:
    """Handle <img> tags."""
    alt = element.get("alt", "image")
    src = element.get("src", "")
    return f"![{alt}]({src})"


def _handle_line_break(_element: Tag, _base_url: str) -> str:
    """Handle <br> tags."""
    return "  \n"


def _handle_skip(_element: Tag, _base_url: str) -> str:
    """Handle tags that should be skipped (script, style, etc.)."""
    return ""


def _has_headerlink_class(element: Tag) -> bool:
    """Check if element has 'headerlink' class (type-safe)."""
    classes = element.get("class")
    if isinstance(classes, str):
        return "headerlink" in classes
    if classes:
        return "headerlink" in classes
    return False


# Dispatch table: tag name -> handler function
_TAG_HANDLERS: dict[str, Callable[[Tag, str], str]] = {
    # Block elements
    "h1": _handle_heading,
    "h2": _handle_heading,
    "h3": _handle_heading,
    "h4": _handle_heading,
    "h5": _handle_heading,
    "h6": _handle_heading,
    "p": _handle_paragraph,
    "pre": _handle_code_block,
    "ul": _handle_list,
    "ol": _handle_list,
    "table": _handle_table,
    "dl": _handle_definition_list,
    "hr": _handle_horizontal_rule,
    "blockquote": _handle_blockquote,
    # Inline formatting
    "strong": _handle_inline_formatting,
    "b": _handle_inline_formatting,
    "em": _handle_inline_formatting,
    "i": _handle_inline_formatting,
    "code": _handle_inline_code,
    "span": _handle_span,
    "a": _handle_link,
    "img": _handle_image,
    "br": _handle_line_break,
    # Skip these tags
    "script": _handle_skip,
    "style": _handle_skip,
    "nav": _handle_skip,
    "footer": _handle_skip,
    "header": _handle_skip,
}


def html_to_markdown(element: Union[Tag, NavigableString], base_url: str = "") -> str:
    """
    Recursively convert HTML element to Markdown.
    Supports: headings, code, lists, tables, links, inline formatting.
    """
    # Base case: text node
    if isinstance(element, NavigableString):
        return _handle_text(element)

    tag_name = element.name.lower() if element.name else ""

    # Skip headerlink anchors
    if _has_headerlink_class(element):
        return ""

    # Dispatch to handler or fallback to recursive children processing
    handler = _TAG_HANDLERS.get(tag_name)
    if handler:
        return handler(element, base_url)

    # Fallback: process children recursively
    return "".join(
        html_to_markdown(cast(Union[Tag, NavigableString], child), base_url)
        for child in element.children
    )


def get_sqlfluff_version(url) -> Optional[str]:
    """Extract SQLFluff version from the main documentation page."""
    def check_version(ver: str, base_url: str, timeout: int = 3) -> bool:
        """Checks if there is a documentation page for the version"""
        ver_url = f"{base_url}/{ver}/reference/rules.html"
        try:
            response = requests.head(ver_url, timeout=timeout, allow_redirects=True)
            return response.status_code < 400
        except requests.RequestException:
            return False

    tags_resp = requests.get(f"https://api.github.com/repos/sqlfluff/sqlfluff/tags")
    tags = [t['name'].lstrip('v') for t in tags_resp.json()]

    base_docs = "https://docs.sqlfluff.com/en"
    valid_versions = []

    logger.info("Search for the current version")
    for tag in tags:
        if check_version(tag, base_docs):
            valid_versions.append(tag)
            logger.debug(f"✅ {tag}")
        else:
            logger.debug(f"❌ {tag}")
        time.sleep(0.2) # to avoid getting 429 from the server

    valid_versions.sort(key=lambda x: version.parse(x), reverse=True)
    return valid_versions[0]


def fetch_page(url: str, timeout: int = REQUEST_TIMEOUT) -> Optional[str]:
    """Fetch webpage content with error handling"""
    try:
        logger.info("Fetching %s", url)
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, timeout=timeout, headers=headers)
        response.raise_for_status()
        response.encoding = response.apparent_encoding or "utf-8"
        return response.text
    except requests.RequestException as e:
        logger.error("Failed to fetch %s: %s", url, e)
        return None


def parse_rule_table(soup: BeautifulSoup):
    """Parse the rule table"""
    rules: List[str] = []
    table = soup.find("table", class_="docutils") or soup.find("table")
    if not table:
        return rules

    rows = table.find_all("tr")
    for row in rows[1:]:
        rule = parse_rule_row(row)
        rules.append(rule)

    return rules


def parse_rule_row(row):
    """Parse the rule table row"""
    cells = row.find_all("td")

    if len(cells) < 4:
        rule_name_cell = cells[0]
    else:
        rule_name_cell = cells[1]
    rule_name_elem = (rule_name_cell.find("code"))
    rule_name = rule_name_elem.get_text(strip=True)

    return rule_name


def parse_main_page(page: str) -> List[SQLFluffRule]:
    """Extracts links to rules."""
    soup = BeautifulSoup(page, "html.parser")
    rules: List[SQLFluffRule] = []

    index_section = soup.find(id="rule-index")
    if not index_section:
        logger.error("Could not find rule-index section in page")
        return rules

    rule_dls: List[Tag] = []
    current: Optional[Tag] = index_section

    rules_in_table = parse_rule_table(soup)

    while current:
        next_elem = current.find_next()
        if next_elem is None:
            break

        if next_elem.name == "dl" and next_elem.get("class"):
            classes = next_elem.get("class")
            if isinstance(classes, list) and "sqlfluff" in classes and "rule" in classes:
                rule_dls.append(next_elem)
            elif isinstance(classes, str) and "sqlfluff" in classes and "rule" in classes:
                rule_dls.append(next_elem)

        current = current.find_next()

    if not rule_dls:
        logger.warning("No rule definitions found after rule-index")
        return rules

    for dl in tqdm(rule_dls, desc="Parsing rules", disable=logger.level > logging.INFO):
        dts = dl.find_all("dt")
        code_dt = dts[0]
        code_id = code_dt.get("id", "")
        if not code_id or not code_id.startswith("rule-"):
            continue
        rule_code = code_id.replace("rule-", "")

        if not re.match(r"^[A-Z]{2}\d{2}$", rule_code):
            continue

        name_dt = dts[1]
        name_id = name_dt.get("id", "")

        if name_id and name_id.startswith("rule-"):
            rule_name = name_id.replace("rule-", "")
        else:
            name_span = name_dt.find("span", class_="sig-name descname")
            rule_name = name_span.get_text(strip=True) if name_span else rule_code

        logger.debug(f"{rule_name} -> rules_in_table" if rule_name in rules_in_table else f"{rule_name} -x rules_in_table")
        if rule_name not in rules_in_table:
            continue

        dd = dl.find("dd")
        content_section = dd.find("section") if dd else None

        content_md = ""
        if content_section:
            content_md = html_to_markdown(content_section, page)
            content_md = re.sub(r"\n{3,}", "\n\n", content_md).strip()

        if not content_md:
            content_md = "⚠️ Description needs to be filled manually."

        rule = SQLFluffRule(
            rule_code=rule_code,
            rule_name=rule_name,
            link=BASE_URL,
            content_md=content_md,
        )
        rules.append(rule)

    return rules


def main():
    parser = argparse.ArgumentParser(
        description="SQLFluff rules Parser -> Markdown KB"
    )
    parser.add_argument(
        "-u",
        "--url",
        type=str,
        default=BASE_URL,
        help="URL to SQLFluff rules documentation",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=str(OUTPUT_BASE_DIR),
        help="Base directory for output",
    )
    parser.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="Overwrite existing files"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Parse but don't save files"
    )

    args = parser.parse_args()

    page = fetch_page(args.url)
    if not page:
        logger.error("Failed to fetch documentation page")
        return 1

    # Updating the markdown SQLFluff version
    version_str = get_sqlfluff_version(BASE_DOCS)
    logger.info(f"Latest SQLFluff version: {version_str}")
    content = README_PATH.read_text(encoding="utf-8")
    new_content = re.sub(
        f"{re.escape(VERSION_MARKER_START)}.*?{re.escape(VERSION_MARKER_END)}",
        f"{VERSION_MARKER_START} SQLFluff v{version_str} {VERSION_MARKER_END}",
        content,
        flags=re.DOTALL,
    )
    README_PATH.write_text(new_content, encoding="utf-8")

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    rules = parse_main_page(page)
    logger.info("🔗 Rules found: %d", len(rules))

    if args.dry_run:
        logger.info("\n📋 An example of a card (the first 1500 characters):")
        logger.info(rules[0].to_markdown()[:1500] + "\n...")
        sys.exit(0)

    saved = skipped = 0
    for rule in rules:
        filename = f"{rule.rule_code}-{rule.rule_name}.md"
        filepath = output_dir / filename

        if filepath.exists() and not args.force:
            skipped += 1
            continue

        filepath.write_text(rule.to_markdown(), encoding="utf-8")
        saved += 1

    index_path = output_dir / "sqlfluff_index.json"
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump([r.to_dict() for r in rules], f, ensure_ascii=False, indent=2)

    logger.info("📊 Index: %s", index_path)
    logger.info("✨ Done: %d saved, %d skipped", saved, skipped)

    return 0


if __name__ == "__main__":
    main()
