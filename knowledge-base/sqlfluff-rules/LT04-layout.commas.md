---
id: sqlfluff-LT04
rule_code: "LT04"
rule_name: "layout.commas"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Leading/Trailing comma enforcement.

The configuration for whether operators should be `trailing` or
`leading` is part of [Configuring Layout](/layout.html#layoutconfig). The default configuration is:

```
[sqlfluff:layout:type:comma]
line_position = trailing
```

This rule is `sqlfluff fix` compatible.

**Name**: `layout.commas`

**Aliases**: `L019`

**Groups**: `all`, `layout`

**Anti-pattern**

There is a mixture of leading and trailing commas.

```
SELECT
    a
    , b,
    c
FROM foo
```

**Best practice**

By default, SQLFluff prefers trailing commas. However it
is configurable for leading commas. The chosen style must be used
consistently throughout your SQL.

```
SELECT
    a,
    b,
    c
FROM foo

-- Alternatively, set the configuration file to 'leading'
-- and then the following would be acceptable:

SELECT
    a
    , b
    , c
FROM foo
```