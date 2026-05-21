---
id: sqlfluff-CV07
rule_code: "CV07"
rule_name: "convention.statement_brackets"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Top-level statements should not be wrapped in brackets.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.statement_brackets`

**Aliases**: `L053`

**Groups**: `all`, `convention`

**Anti-pattern**

A top-level statement is wrapped in brackets.

```
(SELECT
     foo
 FROM bar)

 -- This also applies to statements containing a sub-query.

 (SELECT
     foo
 FROM (SELECT * FROM bar))
```

**Best practice**

Don’t wrap top-level statements in brackets.

```
SELECT
     foo
 FROM bar

 -- Likewise for statements containing a sub-query.

 SELECT
     foo
 FROM (SELECT * FROM bar)
```