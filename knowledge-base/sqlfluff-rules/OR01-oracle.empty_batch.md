---
id: sqlfluff-OR01
rule_code: "OR01"
rule_name: "oracle.empty_batch"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Remove empty batches.

This rule is `sqlfluff fix` compatible.

**Name**: `oracle.empty_batch`

**Groups**: `all`, `oracle`

**Anti-pattern**

Empty batches (containing only / statements) should be removed.

```
SELECT 1 FROM DUAL;

 /

 /
```

**Best practice**

Remove empty batches.

```
SELECT 1 FROM DUAL;

 /
```