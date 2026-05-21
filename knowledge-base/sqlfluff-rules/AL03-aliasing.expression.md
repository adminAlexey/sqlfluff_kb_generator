---
id: sqlfluff-AL03
rule_code: "AL03"
rule_name: "aliasing.expression"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Column expression without alias. Use explicitASclause.

**Name**: `aliasing.expression`

**Aliases**: `L013`

**Groups**: `all`, `core`, `aliasing`

**Configuration**

- `allow_scalar`: Whether or not to allow a single element in the  select clause to be without an alias. Must be one of `[True, False]`.

**Anti-pattern**

In this example, there is no alias for both sums.

```
SELECT
    sum(a),
    sum(b)
FROM foo
```

**Best practice**

Add aliases.

```
SELECT
    sum(a) AS a_sum,
    sum(b) AS b_sum
FROM foo
```