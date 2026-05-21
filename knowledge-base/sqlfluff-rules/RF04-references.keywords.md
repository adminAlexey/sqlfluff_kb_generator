---
id: sqlfluff-RF04
rule_code: "RF04"
rule_name: "references.keywords"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Keywords should not be used as identifiers.

Although unreserved keywords can be used as identifiers,
and reserved words can be used as quoted identifiers,
best practice is to avoid where possible, to avoid any
misunderstandings as to what the alias represents.

**Name**: `references.keywords`

**Aliases**: `L029`

**Groups**: `all`, `references`

**Configuration**

- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.
- `quoted_identifiers_policy`: Types of quoted identifiers to flag violations for. Must be one of `['all', 'aliases', 'column_aliases', 'table_aliases', 'none']`.
- `unquoted_identifiers_policy`: Types of unquoted identifiers to flag violations for. Must be one of `['all', 'aliases', 'column_aliases', 'table_aliases']`.

Note

Note that reserved keywords cannot be used as unquoted identifiers
and will cause parsing errors and so are not covered by this rule.

**Anti-pattern**

In this example, `SUM` (built-in function) is used as an alias.

```
SELECT
    sum.a
FROM foo AS sum
```

**Best practice**

Avoid keywords as the name of an alias.

```
SELECT
    vee.a
FROM foo AS vee
```