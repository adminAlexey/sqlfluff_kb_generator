---
id: sqlfluff-LT14
rule_code: "LT14"
rule_name: "layout.keyword_newline"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Keyword clauses should follow a standard for being before/after newlines.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.keyword_newline`

**Groups**: `all`, `layout`

**Anti-pattern**

In this example, the keyword are not at the beginning of or alone on the line.

```
SELECT 'a' AS col FROM tab WHERE x = 4 ORDER BY y LIMIT 5
```

**Best practice**

```
SELECT 'a' AS col
FROM tab
WHERE x = 4
ORDER BY y
LIMIT 5
```

```
SELECT 'a' AS col
FROM
    tab
WHERE
    x = 4
ORDER BY
    y
LIMIT
    5
```