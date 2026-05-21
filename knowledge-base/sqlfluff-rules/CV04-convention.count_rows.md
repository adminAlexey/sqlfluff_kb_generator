---
id: sqlfluff-CV04
rule_code: "CV04"
rule_name: "convention.count_rows"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Use consistent syntax to express “count number of rows”.

**Note:**
: If bothprefer_count_1andprefer_count_0are set to true
thenprefer_count_1has precedence.

`COUNT(*)`, `COUNT(1)`, and even `COUNT(0)` are equivalent syntaxes
in many SQL engines due to optimizers interpreting these instructions as
“count number of rows in result”.

The [ANSI-92](http://msdn.microsoft.com/en-us/library/ms175997.aspx) spec mentions the `COUNT(*)` syntax specifically as
having a special meaning:

> If COUNT(*) is specified, then
> the result is the cardinality of T.

So by default, SQLFluff enforces the consistent use of `COUNT(*)`.

If the SQL engine you work with, or your team, prefers `COUNT(1)` or
`COUNT(0)` over `COUNT(*)`, you can configure this rule to consistently
enforce your preference.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.count_rows`

**Aliases**: `L047`

**Groups**: `all`, `core`, `convention`

**Configuration**

- `prefer_count_0`: Should count(0) be preferred over count(*) and count(1)? Must be one of `[True, False]`.
- `prefer_count_1`: Should count(1) be preferred over count(*) and count(0)? Must be one of `[True, False]`.

**Anti-pattern**

```
select
    count(1)
from table_a
```

**Best practice**

Use `count(*)` unless specified otherwise by config `prefer_count_1`,
or `prefer_count_0` as preferred.

```
select
    count(*)
from table_a
```