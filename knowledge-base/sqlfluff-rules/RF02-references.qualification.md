---
id: sqlfluff-RF02
rule_code: "RF02"
rule_name: "references.qualification"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### References should be qualified if select has more than one referenced table/view.

**Name**: `references.qualification`

**Aliases**: `L027`

**Groups**: `all`, `references`

**Configuration**

- `subqueries_ignore_external_references`: If `True`, parent query references are not included as potentially ambiguous in subqueries. Defaults to `False`. Must be one of `[True, False]`.

Note

Except if they’re present in a `USING` clause.

**Anti-pattern**

In this example, the reference `vee` has not been declared,
and the variables `a` and `b` are potentially ambiguous.

```
SELECT a, b
FROM foo
LEFT JOIN vee ON vee.a = foo.a
```

**Best practice**

Add the references.

```
SELECT foo.a, vee.b
FROM foo
LEFT JOIN vee ON vee.a = foo.a
```