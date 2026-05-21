# SQLFluff KB Generator

<!-- SQLFLUFF_VERSION_START --> SQLFluff v4.0.1.post1 <!-- SQLFLUFF_VERSION_END -->

Automatically transforms SQLFluff's official documentation into clean, structured Markdown cards optimized for **Retrieval-Augmented Generation (RAG)** pipelines. 

Instead of manually curating linting rules or parsing fragmented HTML, this tool fetches the latest documentation directly from the official docs, converts it into a consistent format, and outputs ready-to-index files alongside a JSON manifest.

### 🔍 Why it exists
LLM-powered SQL assistants and static analysis bots need accurate, up-to-date linting rules. This parser bridges the gap between SQLFluff's evolving documentation and static RAG knowledge bases, ensuring your AI tools always reference the correct rule behavior, examples, and auto-fix commands.

### ✨ Key Features
- **Live fetching**: No local HTML dumps. Parses directly from the official documentation.
- **RAG-optimized output**: Consistent YAML frontmatter, clean Markdown, and a machine-readable `sqlfluff_index.json`.
- **Smart conversion**: Custom HTML→Markdown dispatcher that preserves code blocks, tables, links, and admonitions.
- **Version-aware**: Automatically detects the latest SQLFluff version and organizes output by release.
- **Production-ready**: Type-safe, fully logged, `uv`-managed, and ready for CI/CD.

### 🚀 Quick Start

Installation

```bash
uv sync
```

Run the application

```bash
uv run main.py
```

### ⚙️ CLI Options
| Flag | Description | Default |
|------|-------------|---------|
| `-u, --url` | Documentation URL | `https://docs.sqlfluff.com/en/stable/reference/rules.html` |
| `-o, --output` | Output directory | `knowledge-base/sqlfluff-rules` |
| `-f, --force` | Overwrite existing files | `False` |
| `--dry-run` | Parse without saving | `False` |