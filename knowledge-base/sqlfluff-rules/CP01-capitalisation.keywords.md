---
id: sqlfluff-CP01
rule_code: "CP01"
rule_name: "capitalisation.keywords"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inconsistent capitalisation of keywords.

This rule is `sqlfluff fix` compatible.

**Name**: `capitalisation.keywords`

**Aliases**: `L010`

**Groups**: `all`, `core`, `capitalisation`

**Configuration**

- `capitalisation_policy`: The capitalisation policy to enforce. Must be one of `['consistent', 'upper', 'lower', 'capitalise']`.
- `ignore_words`: Comma separated list of words to ignore from rule.
- `ignore_words_regex`: Words to ignore from rule if they are a partial match for the regular expression. To ignore only full matches you can use `^` (beginning of text) and `$` (end of text). Due to regular expression operator precedence, it is good practice to use parentheses around everything between `^` and `$`.

**Anti-pattern**

In this example, `select` is in lower-case whereas `FROM` is in upper-case.

```
select
    a
FROM foo
```

**Best practice**

Make all keywords either in upper-case or in lower-case.

```
SELECT
    a
FROM foo

-- Also good

select
    a
from foo
```