---
id: sqlfluff-ST04
rule_code: "ST04"
rule_name: "structure.nested_case"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### NestedCASEstatement inELSEclause could be flattened.

This rule is `sqlfluff fix` compatible.

**Name**: `structure.nested_case`

**Aliases**: `L058`

**Groups**: `all`, `structure`

**Anti-pattern**

In this example, the outer `CASE`’s `ELSE` is an unnecessary, nested `CASE`.

```
SELECT
  CASE
    WHEN species = 'Cat' THEN 'Meow'
    ELSE
    CASE
       WHEN species = 'Dog' THEN 'Woof'
    END
  END as sound
FROM mytable
```

**Best practice**

Move the body of the inner `CASE` to the end of the outer one.

```
SELECT
  CASE
    WHEN species = 'Cat' THEN 'Meow'
    WHEN species = 'Dog' THEN 'Woof'
  END AS sound
FROM mytable
```