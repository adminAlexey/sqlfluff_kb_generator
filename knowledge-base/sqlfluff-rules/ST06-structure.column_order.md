---
id: sqlfluff-ST06
rule_code: "ST06"
rule_name: "structure.column_order"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Select wildcards then simple targets before calculations and aggregates.

This rule is `sqlfluff fix` compatible.

**Name**: `structure.column_order`

**Aliases**: `L034`

**Groups**: `all`, `structure`

**Anti-pattern**

```
select
    a,
    *,
    row_number() over (partition by id order by date) as y,
    b
from x
```

**Best practice**

Order `select` targets in ascending complexity

```
select
    *,
    a,
    b,
    row_number() over (partition by id order by date) as y
from x
```