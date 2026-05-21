---
id: sqlfluff-CV09
rule_code: "CV09"
rule_name: "convention.blocked_words"
category: "sqlfluff"
tags: ["sql"]
related: []
source: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
link: "https://docs.sqlfluff.com/en/stable/reference/rules.html"
---
### Block a list of configurable words from being used.

This generic rule can be useful to prevent certain keywords, functions, or objects
from being used. Only whole words can be blocked, not phrases, nor parts of words.

This block list is case insensitive.

**Example use cases**

- We prefer `BOOL` over `BOOLEAN` and there is no existing rule to enforce
this. Until such a rule is written, we can add `BOOLEAN` to the deny list
to cause a linting error to flag this.
- We have deprecated a schema/table/function and want to prevent it being used
in future. We can add that to the denylist and then add a `-- noqa: CV09` for
the few exceptions that still need to be in the code base for now.

**Name**: `convention.blocked_words`

**Aliases**: `L062`

**Groups**: `all`, `convention`

**Configuration**

- `blocked_regex`: Optional, regex of blocked pattern which should not be used in statements.
- `blocked_words`: Optional, comma-separated list of blocked words which should not be used in statements.
- `match_source`: Optional, also match regex of blocked pattern before applying templating.

**Anti-pattern**

If the `blocked_words` config is set to `deprecated_table,bool` then the
following will flag:

```
SELECT * FROM deprecated_table WHERE 1 = 1;
CREATE TABLE myschema.t1 (a BOOL);
```

**Best practice**

Do not used any blocked words:

```
SELECT * FROM another_table WHERE 1 = 1;
CREATE TABLE myschema.t1 (a BOOLEAN);
```