---
id: sqlfluff-ST03
rule_code: "ST03"
rule_name: "structure.unused_cte"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Query defines a CTE (common-table expression) but does not use it.

**Name**: `structure.unused_cte`

**Aliases**: `L045`

**Groups**: `all`, `core`, `structure`

**Anti-pattern**

Defining a CTE that is not used by the query is harmless, but it means
the code is unnecessary and could be removed.

```
WITH cte1 AS (
  SELECT a
  FROM t
),
cte2 AS (
  SELECT b
  FROM u
)

SELECT *
FROM cte1
```

**Best practice**

Remove unused CTEs.

```
WITH cte1 AS (
  SELECT a
  FROM t
)

SELECT *
FROM cte1
```