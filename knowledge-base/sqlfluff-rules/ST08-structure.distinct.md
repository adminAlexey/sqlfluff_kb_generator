---
id: sqlfluff-ST08
rule_code: "ST08"
rule_name: "structure.distinct"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### DISTINCTused with parentheses.

This rule is `sqlfluff fix` compatible.

**Name**: `structure.distinct`

**Aliases**: `L015`

**Groups**: `all`, `structure`, `core`

**Anti-pattern**

In this example, parentheses are not needed and confuse
`DISTINCT` with a function. The parentheses can also be misleading
about which columns are affected by the `DISTINCT` (all the columns!).

```
SELECT DISTINCT(a), b FROM foo
```

**Best practice**

Remove parentheses to be clear that the `DISTINCT` applies to
both columns.

```
SELECT DISTINCT a, b FROM foo
```