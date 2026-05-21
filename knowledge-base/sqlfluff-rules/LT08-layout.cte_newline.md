---
id: sqlfluff-LT08
rule_code: "LT08"
rule_name: "layout.cte_newline"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Blank line expected but not found after CTE closing bracket.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.cte_newline`

**Aliases**: `L022`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

There is no blank line after the CTE closing bracket. In queries with many
CTEs, this hinders readability.

```
WITH plop AS (
    SELECT * FROM foo
)
SELECT a FROM plop
```

**Best practice**

Add a blank line.

```
WITH plop AS (
    SELECT * FROM foo
)

SELECT a FROM plop
```