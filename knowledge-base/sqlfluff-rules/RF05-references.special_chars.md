---
id: sqlfluff-RF05
rule_code: "RF05"
rule_name: "references.special_chars"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Do not use special characters in identifiers.

**Name**: `references.special_chars`

**Aliases**: `L057`

**Groups**: `all`, `references`

**Configuration**

- `additional_allowed_characters`: Optional list of extra allowed characters, in addition to alphanumerics (A-Z, a-z, 0-9) and underscores.
- `allow_space_in_identifier`: Should spaces in identifiers be allowed? Must be one of `[True, False]`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.
- `quoted_identifiers_policy`: Types of quoted identifiers to flag violations for. Must be one of `['all', 'aliases', 'column_aliases', 'table_aliases', 'none']`.
- `unquoted_identifiers_policy`: Types of unquoted identifiers to flag violations for. Must be one of `['all', 'aliases', 'column_aliases', 'table_aliases']`.

**Anti-pattern**

Using special characters within identifiers when creating or aliasing objects.

```
CREATE TABLE DBO.ColumnNames
(
    [Internal Space] INT,
    [Greater>Than] INT,
    [Less<Than] INT,
    Number# INT
)
```

**Best practice**

Identifiers should include only alphanumerics and underscores.

```
CREATE TABLE DBO.ColumnNames
(
    [Internal_Space] INT,
    [GreaterThan] INT,
    [LessThan] INT,
    NumberVal INT
)
```