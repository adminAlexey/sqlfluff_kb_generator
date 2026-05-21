---
id: sqlfluff-CV06
rule_code: "CV06"
rule_name: "convention.terminator"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Statements must end with a semi-colon.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.terminator`

**Aliases**: `L052`

**Groups**: `all`, `convention`

**Configuration**

- `multiline_newline`: Should semi-colons be placed on a new line after multi-line statements? Must be one of `[True, False]`.
- `require_final_semicolon`: Should final semi-colons be required? (N.B. forcing trailing semi-colons is not recommended for dbt users as it can cause issues when wrapping the query within other SQL queries). Must be one of `[True, False]`.

**Anti-pattern**

A statement is not immediately terminated with a semi-colon. The `•` represents
space.

```
SELECT
     a
 FROM foo

 ;

 SELECT
     b
 FROM bar••;
```

**Best practice**

Immediately terminate the statement with a semi-colon.

```
SELECT
     a
 FROM foo;
```