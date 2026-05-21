---
id: sqlfluff-CV08
rule_code: "CV08"
rule_name: "convention.left_join"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### UseLEFTJOINinstead ofRIGHTJOIN.

**Name**: `convention.left_join`

**Aliases**: `L055`

**Groups**: `all`, `convention`

**Anti-pattern**

`RIGHT JOIN` is used.

```
SELECT
     foo.col1,
     bar.col2
 FROM foo
 RIGHT JOIN bar
     ON foo.bar_id = bar.id;
```

**Best practice**

Refactor and use `LEFT JOIN` instead.

```
SELECT
     foo.col1,
     bar.col2
 FROM bar
 LEFT JOIN foo
     ON foo.bar_id = bar.id;
```