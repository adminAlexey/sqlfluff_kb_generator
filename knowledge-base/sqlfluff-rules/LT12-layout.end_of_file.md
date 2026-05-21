---
id: sqlfluff-LT12
rule_code: "LT12"
rule_name: "layout.end_of_file"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Files must end with a single trailing newline.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.end_of_file`

**Aliases**: `L009`, `layout.end-of-file`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

The content in file does not end with a single trailing newline. The `$`
represents end of file.

```
SELECT
     a
 FROM foo$

 -- Ending on an indented line means there is no newline
 -- at the end of the file, the • represents space.

 SELECT
 ••••a
 FROM
 ••••foo
 ••••$

 -- Ending on a semi-colon means the last line is not a
 -- newline.

 SELECT
     a
 FROM foo
 ;$

 -- Ending with multiple newlines.

 SELECT
     a
 FROM foo

 $
```

**Best practice**

Add trailing newline to the end. The `$` character represents end of file.

```
SELECT
     a
 FROM foo
 $

 -- Ensuring the last line is not indented so is just a
 -- newline.

 SELECT
 ••••a
 FROM
 ••••foo
 $

 -- Even when ending on a semi-colon, ensure there is a
 -- newline after.

 SELECT
     a
 FROM foo
 ;
 $
```