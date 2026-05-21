---
id: sqlfluff-LT05
rule_code: "LT05"
rule_name: "layout.long_lines"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Line is too long.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.long_lines`

**Aliases**: `L016`

**Groups**: `all`, `core`, `layout`

**Configuration**

- `ignore_comment_clauses`: Should comment clauses (e.g. column comments) be ignored when linting line lengths? Must be one of `[True, False]`.
- `ignore_comment_lines`: Should lines that contain only whitespace and comments be ignored when linting line lengths? Must be one of `[True, False]`.