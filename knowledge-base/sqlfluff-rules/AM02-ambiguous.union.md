---
id: sqlfluff-AM02
rule_code: "AM02"
rule_name: "ambiguous.union"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### UNION[DISTINCT|ALL]is preferred over justUNION.

This rule is `sqlfluff fix` compatible.

**Name**: `ambiguous.union`

**Aliases**: `L033`

**Groups**: `all`, `core`, `ambiguous`

Note

This rule is only enabled for dialects that support `UNION` and
`UNION DISTINCT` (`ansi`, `bigquery`, `clickhouse`,
`databricks`, `db2`, `hive`, `mysql`, `redshift`,
`snowflake`, and `trino`).

**Anti-pattern**

In this example, `UNION DISTINCT` should be preferred over `UNION`, because
explicit is better than implicit.

```
SELECT a, b FROM table_1
UNION
SELECT a, b FROM table_2
```

**Best practice**

Specify `DISTINCT` or `ALL` after `UNION` (note that `DISTINCT` is the
default behavior).

```
SELECT a, b FROM table_1
UNION DISTINCT
SELECT a, b FROM table_2
```