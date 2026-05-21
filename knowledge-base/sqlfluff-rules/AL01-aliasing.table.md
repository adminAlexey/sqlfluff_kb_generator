---
id: sqlfluff-AL01
rule_code: "AL01"
rule_name: "aliasing.table"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Implicit/explicit aliasing of table.

Aliasing of table to follow preference
(requiring an explicit `AS` is the default).

This rule is `sqlfluff fix` compatible.

**Name**: `aliasing.table`

**Aliases**: `L011`

**Groups**: `all`, `aliasing`

**Configuration**

- `aliasing`: Should alias have an explicit AS or is implicit aliasing required? Must be one of `['implicit', 'explicit']`.

**Anti-pattern**

In this example, the alias `voo` is implicit.

```
SELECT
    voo.a
FROM foo voo
```

**Best practice**

Add `AS` to make it explicit.

```
SELECT
    voo.a
FROM foo AS voo
```