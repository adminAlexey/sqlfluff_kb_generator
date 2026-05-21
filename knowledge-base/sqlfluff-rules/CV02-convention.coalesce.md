---
id: sqlfluff-CV02
rule_code: "CV02"
rule_name: "convention.coalesce"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### UseCOALESCEinstead ofIFNULLorNVL.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.coalesce`

**Aliases**: `L060`

**Groups**: `all`, `convention`

**Anti-pattern**

`IFNULL` or `NVL` are used to fill `NULL` values.

```
SELECT ifnull(foo, 0) AS bar,
FROM baz;

SELECT nvl(foo, 0) AS bar,
FROM baz;
```

**Best practice**

Use `COALESCE` instead.
`COALESCE` is universally supported,
whereas Redshift doesn’t support `IFNULL`
and BigQuery doesn’t support `NVL`.
Additionally, `COALESCE` is more flexible
and accepts an arbitrary number of arguments.

```
SELECT coalesce(foo, 0) AS bar,
FROM baz;
```