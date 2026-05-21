---
id: sqlfluff-CV12
rule_code: "CV12"
rule_name: "convention.join_condition"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### UseJOIN … ON …instead ofWHERE …for join conditions.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.join_condition`

**Groups**: `all`, `convention`

**Anti-pattern**

Using WHERE clause for join conditions.

```
SELECT
    foo.a
    , bar.b
FROM foo
JOIN bar
WHERE foo.x = bar.y;
```

**Best practice**

Use JOIN ON clause for join condition.

```
SELECT
    foo.a
    , bar.b
FROM foo
JOIN bar
ON foo.x = bar.y;
```