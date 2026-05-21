---
id: sqlfluff-ST01
rule_code: "ST01"
rule_name: "structure.else_null"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Do not specifyelsenullin a case when statement (redundant).

This rule is `sqlfluff fix` compatible.

**Name**: `structure.else_null`

**Aliases**: `L035`

**Groups**: `all`, `structure`

**Anti-pattern**

```
select
    case
        when name like '%cat%' then 'meow'
        when name like '%dog%' then 'woof'
        else null
    end
from x
```

**Best practice**

Omit `else null`

```
select
    case
        when name like '%cat%' then 'meow'
        when name like '%dog%' then 'woof'
    end
from x
```