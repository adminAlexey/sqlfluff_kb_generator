---
id: sqlfluff-ST05
rule_code: "ST05"
rule_name: "structure.subquery"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Join/From clauses should not contain subqueries. Use CTEs instead.

By default this rule is configured to allow subqueries within `FROM`
clauses but not within `JOIN` clauses. If you prefer a stricter lint
then this is configurable.

This rule is `sqlfluff fix` compatible.

**Name**: `structure.subquery`

**Aliases**: `L042`

**Groups**: `all`, `structure`

**Configuration**

- `forbid_subquery_in`: Which clauses should be linted for subqueries? Must be one of `['join', 'from', 'both']`.

Note

Some dialects don’t allow CTEs, and for those dialects
this rule makes no sense and should be disabled.

**Anti-pattern**

```
select
    a.x, a.y, b.z
from a
join (
    select x, z from b
) using(x)
```

**Best practice**

```
with c as (
    select x, z from b
)
select
    a.x, a.y, c.z
from a
join c using(x)
```