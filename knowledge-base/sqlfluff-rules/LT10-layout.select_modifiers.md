---
id: sqlfluff-LT10
rule_code: "LT10"
rule_name: "layout.select_modifiers"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### SELECTmodifiers (e.g.DISTINCT) must be on the same line asSELECT.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.select_modifiers`

**Aliases**: `L041`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

```
select
    distinct a,
    b
from x
```

**Best practice**

```
select distinct
    a,
    b
from x
```