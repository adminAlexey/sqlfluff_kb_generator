---
id: sqlfluff-AL02
rule_code: "AL02"
rule_name: "aliasing.column"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Implicit/explicit aliasing of columns.

Aliasing of columns to follow preference
(explicit using an `AS` clause is default).

**Name**: `aliasing.column`

**Aliases**: `L012`

**Groups**: `all`, `core`, `aliasing`

**Configuration**

- `aliasing`: Should alias have an explicit AS or is implicit aliasing required? Must be one of `['implicit', 'explicit']`.

**Anti-pattern**

In this example, the alias for column `a` is implicit.

```
SELECT
    a alias_col
FROM foo
```

**Best practice**

Add `AS` to make it explicit.

```
SELECT
    a AS alias_col
FROM foo
```