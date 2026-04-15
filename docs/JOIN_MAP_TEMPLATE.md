# Join Map Template

| Left Table | Right Table | Join Keys | Expected Cardinality | Validation Check | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| leases_clean | markets_quarterly | `market`, `quarter` | many-to-one | row count should not increase | Wrangling lead | draft |
