---
id: sqlfluff-AL06
rule_code: "AL06"
rule_name: "aliasing.length"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Enforce table alias lengths in from clauses and join conditions.

**Name**: `aliasing.length`

**Aliases**: `L066`

**Groups**: `all`, `core`, `aliasing`

**Configuration**

- `max_alias_length`: The maximum length of an alias to allow without raising a violation. Must be one of `range(0, 1000)`.
- `min_alias_length`: The minimum length of an alias to allow without raising a violation. Must be one of `range(0, 1000)`.

**Anti-pattern**

In this example, alias `o` is used for the orders table.

```
SELECT
    SUM(o.amount) as order_amount,
FROM orders as o
```

**Best practice**

Avoid aliases. Avoid short aliases when aliases are necessary.

See also: AL07.

```
SELECT
    SUM(orders.amount) as order_amount,
FROM orders

SELECT
    replacement_orders.amount,
    previous_orders.amount
FROM
    orders AS replacement_orders
JOIN
    orders AS previous_orders
    ON replacement_orders.id = previous_orders.replacement_id
```