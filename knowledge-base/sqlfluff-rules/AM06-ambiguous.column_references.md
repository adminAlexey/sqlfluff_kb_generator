---
id: sqlfluff-AM06
rule_code: "AM06"
rule_name: "ambiguous.column_references"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inconsistent column references inGROUPBY/ORDERBYclauses.

**Name**: `ambiguous.column_references`

**Aliases**: `L054`

**Groups**: `all`, `core`, `ambiguous`

**Configuration**

- `group_by_and_order_by_style`: The expectation for using explicit column name references or implicit positional references. Must be one of `['consistent', 'implicit', 'explicit']`.

Note

`ORDER BY` clauses from `WINDOW` clauses are ignored by this rule.

**Anti-pattern**

A mix of implicit and explicit column references are used in a `GROUP BY`
clause.

```
SELECT
     foo,
     bar,
     sum(baz) AS sum_value
 FROM fake_table
 GROUP BY
     foo, 2;

 -- The same also applies to column
 -- references in ORDER BY clauses.

 SELECT
     foo,
     bar
 FROM fake_table
 ORDER BY
     1, bar;
```

**Best practice**

Reference all `GROUP BY`/`ORDER BY` columns either by name or by position.

```
-- GROUP BY: Explicit
 SELECT
     foo,
     bar,
     sum(baz) AS sum_value
 FROM fake_table
 GROUP BY
     foo, bar;

 -- ORDER BY: Explicit
 SELECT
     foo,
     bar
 FROM fake_table
 ORDER BY
     foo, bar;

 -- GROUP BY: Implicit
 SELECT
     foo,
     bar,
     sum(baz) AS sum_value
 FROM fake_table
 GROUP BY
     1, 2;

 -- ORDER BY: Implicit
 SELECT
     foo,
     bar
 FROM fake_table
 ORDER BY
     1, 2;
```