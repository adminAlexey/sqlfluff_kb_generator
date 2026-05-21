---
id: sqlfluff-LT06
rule_code: "LT06"
rule_name: "layout.functions"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Function name not immediately followed by parenthesis.

This rule is `sqlfluff fix` compatible.

**Name**: `layout.functions`

**Aliases**: `L017`

**Groups**: `all`, `core`, `layout`

**Anti-pattern**

In this example, there is a space between the function and the parenthesis.

```
SELECT
    sum (a)
FROM foo
```

**Best practice**

Remove the space between the function and the parenthesis.

```
SELECT
    sum(a)
FROM foo
```