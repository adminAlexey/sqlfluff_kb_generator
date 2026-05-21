---
id: sqlfluff-AM05
rule_code: "AM05"
rule_name: "ambiguous.join"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Join clauses should be fully qualified.

By default this rule is configured to enforce fully qualified `INNER JOIN`
clauses, but not `[LEFT/RIGHT/FULL] OUTER JOIN`. If you prefer a stricter
lint then this is configurable.

This rule is `sqlfluff fix` compatible.

**Name**: `ambiguous.join`

**Aliases**: `L051`

**Groups**: `all`, `ambiguous`

**Configuration**

- `fully_qualify_join_types`: Which types of JOIN clauses should be fully qualified? Must be one of `['inner', 'outer', 'both']`.

**Anti-pattern**

A join is used without specifying the **kind** of join.

```
SELECT
     foo
 FROM bar
 JOIN baz;
```

**Best practice**

Use `INNER JOIN` rather than `JOIN`.

```
SELECT
     foo
 FROM bar
 INNER JOIN baz;
```