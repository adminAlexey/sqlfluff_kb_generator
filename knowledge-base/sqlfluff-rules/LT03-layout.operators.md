---
id: sqlfluff-LT03
rule_code: "LT03"
rule_name: "layout.operators"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Operators should follow a standard for being before/after newlines.

The configuration for whether operators should be `trailing` or
`leading` is part of [Configuring Layout](/layout.html#layoutconfig). The default configuration is:

```
[sqlfluff:layout:type:binary_operator]
line_position = leading

[sqlfluff:layout:type:comparison_operator]
line_position = leading
```

This rule is `sqlfluff fix` compatible.

**Name**: `layout.operators`

**Aliases**: `L007`

**Groups**: `all`, `layout`

**Anti-pattern**

In this example, if `line_position = leading` (or unspecified, as is the
default), then the operator `+` should not be at the end of the second line.

```
SELECT
    a +
    b
FROM foo
```

**Best practice**

If `line_position = leading` (or unspecified, as this is the default),
place the operator after the newline.

```
SELECT
    a
    + b
FROM foo
```

If `line_position = trailing`, place the operator before the newline.

```
SELECT
    a +
    b
FROM foo
```