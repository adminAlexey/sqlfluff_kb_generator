---
id: sqlfluff-TQ03
rule_code: "TQ03"
rule_name: "tsql.empty_batch"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Remove empty batches.

This rule is `sqlfluff fix` compatible.

**Name**: `tsql.empty_batch`

**Groups**: `all`, `tsql`

**Anti-pattern**

Empty batches (containing only GO statements) should be removed.

```
CREATE TABLE dbo.test (
     testcol1 INT NOT NULL,
     testcol2 INT NOT NULL
 );

 GO

 GO
```

**Best practice**

Remove empty batches.

```
CREATE TABLE dbo.test (
     testcol1 INT NOT NULL,
     testcol2 INT NOT NULL
 );

 GO
```