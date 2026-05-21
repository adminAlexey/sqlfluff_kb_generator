---
id: sqlfluff-RF06
rule_code: "RF06"
rule_name: "references.quoting"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Unnecessary quoted identifier.

This rule will fail if the quotes used to quote an identifier are (un)necessary
depending on the `force_quote_identifier` configuration. This rule applies to
both column *references* and their *aliases*. The *default* (safe) behaviour is
designed not to unexpectedly corrupt SQL. That means the circumstances in which
quotes can be safely removed depends on the current dialect would resolve the
unquoted variant of the identifier (see below for examples).

Additionally this rule may be configured to a more aggressive setting by setting
`case_sensitive` to `False`, in which case quotes will be removed
regardless of the casing of the contained identifier. Any identifiers which contain
special characters, spaces or keywords will still be left quoted. This setting is
more appropriate for projects or teams where there is more control over the inputs
and outputs of queries, and where it’s more viable to institute rules such
as enforcing that all identifiers are the default casing (and therefore meaning
that using quotes to change the case of identifiers is unnecessary).

| Dialect group | ✅ Example where quotes are safe to remove. | ⚠️ Examples where quotes are not safe to remove. |
| --- | --- | --- |
| NativelyUPPERCASEdialects e.g. Snowflake, BigQuery,
TSQL & Oracle. | Identifiers which, without quotes, would resolve to the default
casing ofFOOi.e."FOO". | Identifiers where the quotes are necessary to preserve case
(e.g."Foo"or"foo"), or where the identifier
contains something invalid without the quotes such as keywords
or special characters e.g."SELECT","WithSpace"or"Special&Characters". |
| Nativelylowercasedialects e.g. Athena,
Hive & Postgres | Identifiers which, without quotes, would resolve to the default
casing offooi.e."foo". | Identifiers where the quotes are necessary to preserve case
(e.g."Foo"or"foo"), or where the identifier
contains something invalid without the quotes such as keywords
or special characters e.g."SELECT","WithSpace"or"Special&Characters". |
| Case insensitive dialects e.g.DuckDBorApache Spark SQL | Any identifiers which are valid without quotes: e.g."FOO","foo","Foo","fOo",FOOandfoowould all resolve to the same object. | Identifiers which contain something invalid without the quotes
such as keywords or special characters e.g."SELECT","WithSpace"or"Special&Characters". |

This rule is closely associated with (and constrained by the same above
factors) as aliasing.self_alias.column (AL09).

When `prefer_quoted_identifiers = False` (default behaviour), the quotes are
unnecessary, except for reserved keywords and special characters in identifiers.

This rule is `sqlfluff fix` compatible.

**Name**: `references.quoting`

**Aliases**: `L059`

**Groups**: `all`, `references`

**Configuration**

- `case_sensitive`: If `False`, comparison is done case in-sensitively. Defaults to `True`. Must be one of `[True, False]`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.
- `prefer_quoted_identifiers`: If `True`, requires every identifier to be quoted. Defaults to `False`. Must be one of `[True, False]`.
- `prefer_quoted_keyword_style`: Preferred quoting style to use when this rule inserts quoted keyword identifiers. This is only fix-compatible for SQLite. Defaults to `double_quotes`. Must be one of `['double_quotes', 'backticks']`.
- `prefer_quoted_keywords`: If `True`, requires every keyword used as an identifier to be quoted. Defaults to `False`. Must be one of `[True, False]`.

**Anti-pattern**

In this example, valid unquoted identifiers,
that are not also reserved keywords, are needlessly quoted.

```
SELECT "foo" as "bar";  -- For lowercase dialects like Postgres
SELECT "FOO" as "BAR";  -- For uppercase dialects like Snowflake
```

**Best practice**

Use unquoted identifiers where possible.

```
SELECT foo as bar;  -- For lowercase dialects like Postgres
SELECT FOO as BAR;  -- For uppercase dialects like Snowflake

-- Note that where the case of the quoted identifier requires
-- the quotes to remain, or where the identifier cannot be
-- unquoted because it would be invalid to do so, the quotes
-- may remain. For example:
SELECT
    "Case_Sensitive_Identifier" as is_allowed,
    "Identifier with spaces or speci@l characters" as this_too,
    "SELECT" as also_reserved_words
FROM "My Table With Spaces"
```

When `prefer_quoted_identifiers = True`, the quotes are always necessary, no
matter if the identifier is valid, a reserved keyword, or contains special
characters.

Note

Due to different quotes being used by different dialects supported by
SQLFluff, and those quotes meaning different things in different contexts,
this mode is generally not `sqlfluff fix` compatible.
SQLite is a narrow exception for `prefer_quoted_keywords` and supports
autofix using `prefer_quoted_keyword_style`.

**Anti-pattern**

In this example, a valid unquoted identifier, that is also not a reserved keyword,
is required to be quoted.

```
SELECT 123 as foo
```

**Best practice**
Use quoted identifiers.

```
SELECT 123 as "foo" -- For ANSI, ...
-- or
SELECT 123 as `foo` -- For BigQuery, MySql, ...
```