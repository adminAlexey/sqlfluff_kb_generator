---
id: sqlfluff-AM03
rule_code: "AM03"
rule_name: "ambiguous.order_by"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Ambiguous ordering directions for columns in order by clause.

This rule is `sqlfluff fix` compatible.

**Name**: `ambiguous.order_by`

**Aliases**: `L037`

**Groups**: `all`, `ambiguous`

**Anti-pattern**

```
SELECT
    a, b
FROM foo
ORDER BY a, b DESC
```

**Best practice**

If any columns in the `ORDER BY` clause specify `ASC` or `DESC`, they should
all do so.

```
SELECT
    a, b
FROM foo
ORDER BY a ASC, b DESC
```