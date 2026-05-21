---
id: sqlfluff-CV03
rule_code: "CV03"
rule_name: "convention.select_trailing_comma"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Trailing commas within select clause.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.select_trailing_comma`

**Aliases**: `L038`

**Groups**: `all`, `core`, `convention`

**Configuration**

- `select_clause_trailing_comma`: Should trailing commas within select clauses be required or forbidden? Must be one of `['forbid', 'require']`.

Note

For many database backends this is allowed. For some users
this may be something they wish to enforce (in line with
Python best practice). Many database backends regard this
as a syntax error, and as such the SQLFluff default is to
forbid trailing commas in the select clause.

**Anti-pattern**

```
SELECT
    a,
    b,
FROM foo
```

**Best practice**

```
SELECT
    a,
    b
FROM foo
```