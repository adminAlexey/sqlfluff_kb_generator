---
id: sqlfluff-AM09
rule_code: "AM09"
rule_name: "ambiguous.order_by_limit"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Use of LIMIT and OFFSET without ORDER BY may lead to non-deterministic results.

When using `LIMIT` or `OFFSET`, it’s generally recommended to include
an `ORDER BY` clause to ensure deterministic results.

**Name**: `ambiguous.order_by_limit`

**Groups**: `all`, `ambiguous`

**Anti-pattern**

The following query has LIMIT and OFFSET without ORDER BY, which may return
different results in successive executions.

```
SELECT *
FROM foo
LIMIT 10 OFFSET 5;
```

**Best practice**

Include an `ORDER BY` clause:

```
SELECT *
FROM foo
ORDER BY id
LIMIT 10 OFFSET 5;
```