---
id: sqlfluff-LT11
rule_code: "LT11"
rule_name: "layout.set_operators"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Set operators should be surrounded by newlines.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.set_operators`

**Aliases**: `L065`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

In this example, UNION ALL is not on a line itself.

```
SELECT 'a' AS col UNION ALL
SELECT 'b' AS col
```

**Best practice**

```
SELECT 'a' AS col
UNION ALL
SELECT 'b' AS col
```