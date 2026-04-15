# Data Inventory Template

| Dataset | Grain | Time Unit | Key Fields | Likely Joins | Missingness Risks | Owner | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Example | one row per transaction | quarter | `record_id`, `market` | `market`, `quarter` | company name mostly null | Wrangling lead | validate dedupe rule first |
