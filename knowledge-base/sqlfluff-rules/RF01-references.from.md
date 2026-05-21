---
id: sqlfluff-RF01
rule_code: "RF01"
rule_name: "references.from"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### References cannot reference objects not present inFROMclause.

**Name**: `references.from`

**Aliases**: `L026`

**Groups**: `all`, `core`, `references`

**Configuration**

- `force_enable`: Run this rule even for dialects where this rule is disabled by default. Must be one of `[True, False]`.

Note

This rule is disabled by default for Athena, BigQuery, Databricks, DuckDB, Hive,
Redshift, SOQL and SparkSQL due to the support of things like
structs and lateral views which trigger false positives. It can be
enabled with the `force_enable = True` flag.

**Anti-pattern**

In this example, the reference `vee` has not been declared.

```
SELECT
    vee.a
FROM foo
```

**Best practice**

Remove the reference.

```
SELECT
    a
FROM foo
```