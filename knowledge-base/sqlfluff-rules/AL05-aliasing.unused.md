---
id: sqlfluff-AL05
rule_code: "AL05"
rule_name: "aliasing.unused"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Tables should not be aliased if that alias is not used.

This rule is `sqlfluff fix` compatible.

**Name**: `aliasing.unused`

**Aliases**: `L025`

**Groups**: `all`, `core`, `aliasing`

**Configuration**

- `alias_case_check`: How to handle comparison casefolding in an alias. Must be one of `['dialect', 'case_insensitive', 'quoted_cs_naked_upper', 'quoted_cs_naked_lower', 'case_sensitive']`.

**Anti-pattern**

```
SELECT
    a
FROM foo AS zoo
```

**Best practice**

Use the alias or remove it. An unused alias makes code
harder to read without changing any functionality.

```
SELECT
    zoo.a
FROM foo AS zoo

-- Alternatively...

SELECT
    a
FROM foo
```