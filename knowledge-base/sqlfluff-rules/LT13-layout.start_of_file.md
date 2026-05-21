---
id: sqlfluff-LT13
rule_code: "LT13"
rule_name: "layout.start_of_file"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Files must not begin with newlines or whitespace.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.start_of_file`

**Aliases**: `L050`

**Groups**: `all`, `layout`

**Anti-pattern**

The file begins with newlines or whitespace. The `^`
represents the beginning of the file.

```
^

 SELECT
     a
 FROM foo

 -- Beginning on an indented line is also forbidden,
 -- (the • represents space).

 ••••SELECT
 ••••a
 FROM
 ••••foo
```

**Best practice**

Start file on either code or comment. (The `^` represents the beginning
of the file.)

```
^SELECT
     a
 FROM foo

 -- Including an initial block comment.

 ^/*
 This is a description of my SQL code.
 */
 SELECT
     a
 FROM
     foo

 -- Including an initial inline comment.

 ^--This is a description of my SQL code.
 SELECT
     a
 FROM
     foo
```