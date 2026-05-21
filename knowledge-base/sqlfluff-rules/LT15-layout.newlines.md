---
id: sqlfluff-LT15
rule_code: "LT15"
rule_name: "layout.newlines"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Too many consecutive blank lines.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.newlines`

**Groups**: `all`, `layout`

**Configuration**

- `maximum_empty_lines_between_batches`: The maximum number of empty lines allowed between batches in T-SQL. Batches are separated by GO statements. Must be one of `range(0, 1000)`.
- `maximum_empty_lines_between_statements`: The maximum number of empty lines allowed between statements. Note that currently, the gap _before_ and _after_ the semicolon is considered ‘between’ statements. Must be one of `range(0, 1000)`.
- `maximum_empty_lines_inside_statements`: The maximum number of empty lines allowed inside statements. Must be one of `range(0, 1000)`.

**Anti-pattern**

In this example, the maximum number of empty lines inside a statement is set to 0.

```
SELECT 'a' AS col
FROM tab

WHERE x = 4
ORDER BY y

LIMIT 5
;
```

**Best practice**

```
SELECT 'a' AS col
FROM tab
WHERE x = 4
ORDER BY y
LIMIT 5
;
```