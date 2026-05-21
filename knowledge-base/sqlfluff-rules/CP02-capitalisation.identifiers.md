---
id: sqlfluff-CP02
rule_code: "CP02"
rule_name: "capitalisation.identifiers"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inconsistent capitalisation of unquoted identifiers.

This rule applies to all unquoted identifiers, whether references
or aliases, and whether they refer to columns or other objects (such
as tables or schemas).

This rule is `sqlfluff fix` compatible.

**Name**: `capitalisation.identifiers`

**Aliases**: `L014`

**Groups**: `all`, `core`, `capitalisation`

**Configuration**

- `extended_capitalisation_policy`: The capitalisation policy to enforce, extended with PascalCase, snake_case, and camelCase. This is separate from `capitalisation_policy` as it should not be applied to keywords.Camel, Pascal, and Snake will never be inferred when the policy is set to consistent. This is because snake can cause destructive changes to the identifier, and unlinted code is too easily mistaken for camel and pascal. If, when set to consistent, no consistent case is found, it will default to upper. Must be one of `['consistent', 'upper', 'lower', 'pascal', 'capitalise', 'snake', 'camel']`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.
- `unquoted_identifiers_policy`: Types of unquoted identifiers to flag violations for. Must be one of `['all', 'aliases', 'column_aliases', 'table_aliases']`.

Note

In **most** dialects, unquoted identifiers are treated as case-insensitive
and so the fixes proposed by this rule do not change the interpretation
of the query. **HOWEVER**, some databases (notably Google BigQuery,
Trino and ClickHouse) do take the casing
of *unquoted* identifiers into account when determining the casing of the column
heading in the *result*.

As this feature is only present in a few dialects, and not widely understood
by users, we regard it as *an antipattern*. It is more widely understood that
if the case of an identifier *matters*, then it should be quoted. If you, or
your organisation, do wish to rely on this feature, we recommend that you
disabled this rule (see [Enabling and Disabling Rules](/rule_configuration.html#ruleselection)).

**Anti-pattern**

In this example, unquoted identifier `a` is in lower-case but
`B` is in upper-case.

```
select
    a,
    B
from foo
```

In this more complicated example, there are a mix of capitalisations
in both reference and aliases of columns and tables. That inconsistency
is acceptable when those identifiers are quoted, but not when unquoted.

```
select
    col_1 + Col_2 as COL_3,
    "COL_4" as Col_5
from Foo as BAR
```

**Best practice**

Ensure all unquoted identifiers are either in upper-case or in lower-case.

```
select
    a,
    b
from foo;

-- ...also good...

select
    A,
    B
from foo;

--- ...or for comparison with our more complex example, this too:

select
    col_1 + col_2 as col_3,
    "COL_4" as col_5
from foo as bar
```