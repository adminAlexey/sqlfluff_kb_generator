---
id: sqlfluff-LT02
rule_code: "LT02"
rule_name: "layout.indent"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Incorrect Indentation.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.indent`

**Aliases**: `L002`, `L003`, `L004`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

The `•` character represents a space and the `→` character represents a tab.
In this example, the third line contains five spaces instead of four and
the second line contains two spaces and one tab.

```
SELECT
 ••→a,
 •••••b
 FROM foo
```

**Best practice**

Change the indentation to use a multiple of four spaces. This example also
assumes that the `indent_unit` config value is set to `space`. If it
had instead been set to `tab`, then the indents would be tabs instead.

```
SELECT
 ••••a,
 ••••b
 FROM foo
```