---
id: sqlfluff-CV05
rule_code: "CV05"
rule_name: "convention.is_null"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Comparisons with NULL should use “IS” or “IS NOT”.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.is_null`

**Aliases**: `L049`

**Groups**: `all`, `core`, `convention`

**Anti-pattern**

In this example, the `=` operator is used to check for `NULL` values.

```
SELECT
    a
FROM foo
WHERE a = NULL
```

**Best practice**

Use `IS` or `IS NOT` to check for `NULL` values.

```
SELECT
    a
FROM foo
WHERE a IS NULL
```