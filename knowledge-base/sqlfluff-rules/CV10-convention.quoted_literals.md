---
id: sqlfluff-CV10
rule_code: "CV10"
rule_name: "convention.quoted_literals"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Consistent usage of preferred quotes for quoted literals.

Some databases allow quoted literals to use either single or double quotes.
Prefer one type of quotes as specified in rule setting, falling back to
alternate quotes to reduce the need for escapes.

Dollar-quoted raw strings are excluded from this rule, as they are mostly used for
literal UDF Body definitions.

This rule is `sqlfluff fix` compatible.

**Name**: `convention.quoted_literals`

**Aliases**: `L064`

**Groups**: `all`, `convention`

**Configuration**

- `force_enable`: Run this rule even for dialects where this rule is disabled by default. Must be one of `[True, False]`.
- `preferred_quoted_literal_style`: Preferred quoting style to use for the quoted literals. If set to `consistent` quoting style is derived from the first quoted literal in the file. Must be one of `['consistent', 'single_quotes', 'double_quotes']`.

Note

This rule only checks quoted literals and not quoted identifiers as they often
cannot interchange single and double quotes

This rule is only enabled for dialects that allow single *and* double quotes for
quoted literals
(currently `bigquery`, `databricks`, `hive`, `mysql`, `sparksql`).
It can be enabled for other dialects with the `force_enable = True` flag.

**Anti-pattern**

```
select
     "abc",
     'abc',
     "\"",
     "abc" = 'abc'
 from foo
```

**Best practice**

Ensure all quoted literals use preferred quotes, unless escaping can be reduced by
using alternate quotes.

```
select
     "abc",
     "abc",
     '"',
     "abc" = "abc"
 from foo
```