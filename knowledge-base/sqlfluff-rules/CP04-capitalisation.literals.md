---
id: sqlfluff-CP04
rule_code: "CP04"
rule_name: "capitalisation.literals"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inconsistent capitalisation of boolean/null literal.

This rule is `sqlfluff fix` compatible.

**Name**: `capitalisation.literals`

**Aliases**: `L040`

**Groups**: `all`, `core`, `capitalisation`

**Configuration**

- `capitalisation_policy`: The capitalisation policy to enforce. Must be one of `['consistent', 'upper', 'lower', 'capitalise']`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.

**Anti-pattern**

In this example, `null` and `false` are in lower-case whereas `TRUE` is in
upper-case.

```
select
    a,
    null,
    TRUE,
    false
from foo
```

**Best practice**

Ensure all literal `null`/`true`/`false` literals are consistently
upper or lower case

```
select
    a,
    NULL,
    TRUE,
    FALSE
from foo

-- Also good

select
    a,
    null,
    true,
    false
from foo
```