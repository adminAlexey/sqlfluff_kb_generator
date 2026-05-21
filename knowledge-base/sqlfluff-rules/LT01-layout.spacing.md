---
id: sqlfluff-LT01
rule_code: "LT01"
rule_name: "layout.spacing"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Inappropriate Spacing.

This rule checks for an enforces the spacing as configured in
[Configuring Layout](/layout.html#layoutconfig). This includes excessive whitespace,
trailing whitespace at the end of a line and also the wrong
spacing between elements on the line. Because of this wide reach
you may find that you wish to add specific configuration in your
project to tweak how specific elements are treated. Rather than
configuration on this specific rule, use the sqlfluff.layout
section of your configuration file to customise how this rule
operates.

The `•` character represents a space in the examples below.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.spacing`

**Aliases**: `L001`, `L005`, `L006`, `L008`, `L023`, `L024`, `L039`, `L048`, `L071`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

```
SELECT
    a,        b(c) as d••
FROM foo••••
JOIN bar USING(a)
```

**Best practice**

- Unless an indent or preceding a comment, whitespace should
be a single space.
- There should also be no trailing whitespace at the ends of lines.
- There should be a space after `USING` so that it’s not confused
for a function.

```
SELECT
    a, b(c) as d
FROM foo
JOIN bar USING (a)
```