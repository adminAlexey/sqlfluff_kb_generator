---
id: sqlfluff-TQ01
rule_code: "TQ01"
rule_name: "tsql.sp_prefix"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### SP_prefix should not be used for user-defined stored procedures in T-SQL.

**Name**: `tsql.sp_prefix`

**Aliases**: `L056`

**Groups**: `all`, `tsql`

**Anti-pattern**

The `SP_` prefix is used to identify system procedures and can adversely
affect performance of the user-defined stored procedure. It can also break
system procedures if there is a naming conflict.

```
CREATE PROCEDURE dbo.sp_pull_data
 AS
 SELECT
     ID,
     DataDate,
     CaseOutput
 FROM table1
```

**Best practice**

Use a different name for the stored procedure.

```
CREATE PROCEDURE dbo.pull_data
 AS
 SELECT
     ID,
     DataDate,
     CaseOutput
 FROM table1

 -- Alternatively prefix with USP_ to
 -- indicate a user-defined stored procedure.

 CREATE PROCEDURE dbo.usp_pull_data
 AS
 SELECT
     ID,
     DataDate,
     CaseOutput
 FROM table1
```