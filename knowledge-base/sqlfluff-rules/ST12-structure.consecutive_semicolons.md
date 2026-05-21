---
id: sqlfluff-ST12
rule_code: "ST12"
rule_name: "structure.consecutive_semicolons"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Consecutive semicolons detected.

This rule flags runs of two or more semicolons (optionally with intervening
whitespace/newlines) which usually indicate an empty statement or an
accidental duplicate terminator.

This rule is `sqlfluff fix` compatible.

**Name**: `structure.consecutive_semicolons`

**Groups**: `all`, `structure`

**Anti-pattern**

```
SELECT 1;;
 ;;SELECT 2;
```

**Best practice**

Collapse duplicate semicolons unless intentionally separating batches.

```
SELECT 1;
 SELECT 2;
```