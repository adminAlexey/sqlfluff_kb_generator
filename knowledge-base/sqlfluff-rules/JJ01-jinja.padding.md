---
id: sqlfluff-JJ01
rule_code: "JJ01"
rule_name: "jinja.padding"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Jinja tags should have a single whitespace on either side.

This rule is only active if the `jinja` templater (or one of it’s
subclasses, like the `dbt` templater) are used for the current file.

This rule is `sqlfluff fix` compatible.

**Name**: `jinja.padding`

**Aliases**: `L046`

**Groups**: `all`, `core`, `jinja`

**Anti-pattern**

Jinja tags with either no whitespace or very long whitespace
are hard to read.

```
SELECT {{    a     }} from {{ref('foo')}}
```

**Best practice**

A single whitespace surrounding Jinja tags, alternatively
longer gaps containing newlines are acceptable.

```
SELECT {{ a }} from {{ ref('foo') }};
 SELECT {{ a }} from {{
     ref('foo')
 }};
```