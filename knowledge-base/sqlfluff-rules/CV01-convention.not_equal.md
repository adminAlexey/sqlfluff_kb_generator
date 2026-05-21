---
id: sqlfluff-CV01
rule_code: "CV01"
rule_name: "convention.not_equal"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Consistent usage of!=or<>for “not equal to” operator.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.not_equal`

**Aliases**: `L061`

**Groups**: `all`, `convention`

**Configuration**

- `preferred_not_equal_style`: The style for using not equal to operator. Defaults to `consistent`. Must be one of `['consistent', 'c_style', 'ansi']`.

**Anti-pattern**

```
SELECT * FROM X WHERE 1 <> 2 AND 3 != 4;
```

**Best practice**

Ensure all “not equal to” comparisons are consistent, not mixing `!=` and `<>`.

```
SELECT * FROM X WHERE 1 != 2 AND 3 != 4;
```