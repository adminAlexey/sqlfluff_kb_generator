---
id: sqlfluff-AM07
rule_code: "AM07"
rule_name: "ambiguous.set_columns"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Queries within set query produce different numbers of columns.

**Name**: `ambiguous.set_columns`

**Aliases**: `L068`

**Groups**: `all`, `ambiguous`

**Anti-pattern**

When writing set expressions, all queries must return the same number of columns.

```
WITH cte AS (
    SELECT
        a,
        b
    FROM foo
)
SELECT * FROM cte
UNION
SELECT
    c,
    d,
    e
 FROM t
```

**Best practice**

Always specify columns when writing set queries
and ensure that they all seleect same number of columns

```
WITH cte AS (
    SELECT a, b FROM foo
)
SELECT
    a,
    b
FROM cte
UNION
SELECT
    c,
    d
FROM t
```