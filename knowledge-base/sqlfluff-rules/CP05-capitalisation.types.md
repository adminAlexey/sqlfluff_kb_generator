---
id: sqlfluff-CP05
rule_code: "CP05"
rule_name: "capitalisation.types"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inconsistent capitalisation of datatypes.

This rule is `sqlfluff fix` compatible.

**Name**: `capitalisation.types`

**Aliases**: `L063`

**Groups**: `all`, `core`, `capitalisation`

**Configuration**

- `extended_capitalisation_policy`: The capitalisation policy to enforce, extended with PascalCase, snake_case, and camelCase. This is separate from `capitalisation_policy` as it should not be applied to keywords.Camel, Pascal, and Snake will never be inferred when the policy is set to consistent. This is because snake can cause destructive changes to the identifier, and unlinted code is too easily mistaken for camel and pascal. If, when set to consistent, no consistent case is found, it will default to upper. Must be one of `['consistent', 'upper', 'lower', 'pascal', 'capitalise', 'snake', 'camel']`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.

**Anti-pattern**

In this example, `int` and `unsigned` are in lower-case whereas
`VARCHAR` is in upper-case.

```
CREATE TABLE t (
    a int unsigned,
    b VARCHAR(15)
);
```

**Best practice**

Ensure all datatypes are consistently upper or lower case

```
CREATE TABLE t (
    a INT UNSIGNED,
    b VARCHAR(15)
);
```