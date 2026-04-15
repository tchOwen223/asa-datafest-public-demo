# Analysis Starter Kit

This folder is the fast path for DataFest analysis work. It is intentionally small and language-light so the team can move quickly on day one.

## Layout

- `analysis/r/` - base-R starter scripts and templates for data audit and QA.
- `analysis/python/` - stdlib-only Python starter scripts and templates for data audit and QA.
- `analysis/data/` - public or synthetic dry-run data only.

## Recommended flow

1. Copy the relevant template into a working script.
2. Point it at the real competition data or the sample CSV.
3. Run the audit first, then QA.
4. Save outputs in your working area, not in raw-data folders.

## Quick start

### R

```bash
Rscript analysis/r/data_audit.R analysis/data/public_dry_run_sample.csv
Rscript analysis/r/qa_checks.R analysis/data/public_dry_run_sample.csv
```

### Python

```bash
python3 analysis/python/data_audit.py analysis/data/public_dry_run_sample.csv
python3 analysis/python/qa_checks.py analysis/data/public_dry_run_sample.csv
```

## What to customize first

- Required columns for your dataset.
- Key fields used to detect duplicates.
- Numeric range rules for obvious data errors.
- Allowed value lists for categorical fields.

## Working rules

- Keep raw competition files out of version control.
- Treat this folder as reproducible starter code, not as a dumping ground.
- Use the sample dataset to verify the pipeline before touching real data.

