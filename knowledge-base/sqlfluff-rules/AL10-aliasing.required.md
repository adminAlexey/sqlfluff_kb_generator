---
id: sqlfluff-AL10
rule_code: "AL10"
rule_name: "aliasing.required"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Derived tables must have an alias.

A derived table (subquery in a `FROM` clause) without an alias will
cause a syntax error in most SQL dialects including MySQL, PostgreSQL,
and T-SQL.

**Name**: `aliasing.required`

**Groups**: `all`, `core`, `aliasing`

**Anti-pattern**

A subquery in a `FROM` clause without an alias.

```
SELECT *
FROM (
    SELECT 1 AS a
)
```

**Best practice**

Add an alias to the derived table.

```
SELECT *
FROM (
    SELECT 1 AS a
) AS derived
```