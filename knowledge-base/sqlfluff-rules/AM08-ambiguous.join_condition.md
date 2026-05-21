---
id: sqlfluff-AM08
rule_code: "AM08"
rule_name: "ambiguous.join_condition"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Implicit cross join detected.

This rule is `sqlfluff fix` compatible.

**Name**: `ambiguous.join_condition`

**Groups**: `all`, `ambiguous`

**Anti-pattern**

Cross joins are valid, but rare in the wild - and more often created by mistake
than on purpose. This rule catches situations where a cross join has been specified,
but not explicitly and so the risk of a mistaken cross join is highly likely.

```
SELECT
     foo
 FROM bar
 JOIN baz;
```

**Best practice**

Use CROSS JOIN.

```
SELECT
     foo
 FROM bar
 CROSS JOIN baz;
```