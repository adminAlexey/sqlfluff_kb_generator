---
id: sqlfluff-LT07
rule_code: "LT07"
rule_name: "layout.cte_bracket"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### WITHclause closing bracket should be on a new line.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.cte_bracket`

**Aliases**: `L018`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

In this example, the closing bracket is on the same line as CTE.

```
WITH zoo AS (
     SELECT a FROM foo)

 SELECT * FROM zoo
```

**Best practice**

Move the closing bracket on a new line.

```
WITH zoo AS (
    SELECT a FROM foo
)

SELECT * FROM zoo
```