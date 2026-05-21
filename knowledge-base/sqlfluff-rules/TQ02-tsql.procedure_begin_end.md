---
id: sqlfluff-TQ02
rule_code: "TQ02"
rule_name: "tsql.procedure_begin_end"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Procedure bodies with multiple statements should be wrapped in BEGIN/END.

This rule is `sqlfluff fix` compatible.

**Name**: `tsql.procedure_begin_end`

**Groups**: `all`, `tsql`

**Anti-pattern**

Procedure bodies with multiple statements should be wrapped in BEGIN/END
for clarity and consistency.

```
CREATE PROCEDURE Reporting.MultipleStatements
 AS
 SELECT
     [ID],
     [DataDate],
     [CaseOutput]
 FROM Table1;

 SELECT
     [ID],
     [DataDate],
     [CaseOutput]
 FROM Table2;
```

**Best practice**

Wrap procedure bodies with multiple statements in BEGIN/END blocks.

```
CREATE PROCEDURE Reporting.MultipleStatements
 AS
 BEGIN
     SELECT
         [ID],
         [DataDate],
         [CaseOutput]
     FROM Table1;

     SELECT
         [ID],
         [DataDate],
         [CaseOutput]
     FROM Table2;
 END
```