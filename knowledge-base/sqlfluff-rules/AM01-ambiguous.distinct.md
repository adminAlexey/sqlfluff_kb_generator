---
id: sqlfluff-AM01
rule_code: "AM01"
rule_name: "ambiguous.distinct"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Ambiguous use ofDISTINCTin aSELECTstatement withGROUPBY.

When using `GROUP BY` a DISTINCT` clause should not be necessary as every
non-distinct `SELECT` clause must be included in the `GROUP BY` clause.

**Name**: `ambiguous.distinct`

**Aliases**: `L021`

**Groups**: `all`, `core`, `ambiguous`

**Anti-pattern**

`DISTINCT` and `GROUP BY` are conflicting.

```
SELECT DISTINCT
    a
FROM foo
GROUP BY a
```

**Best practice**

Remove `DISTINCT` or `GROUP BY`. In our case, removing `GROUP BY` is better.

```
SELECT DISTINCT
    a
FROM foo
```