# 2025 Full-Process Walkthrough

This package shows the full path from public source bundle to judge-facing recommendation.

## End-to-End Flow

```mermaid
flowchart TD
    A["1. Source bundle intake"] --> B["2. Schema audit"]
    B --> C["3. Market-name normalization"]
    C --> D["4. Period labeling"]
    D --> E["5. Sector filtering and feature construction"]
    E --> F["6. Market-context joins"]
    F --> G["7. Recommendation rules"]
    G --> H["8. Charts and story packaging"]
    H --> I["9. Client-facing playbook"]
```

## Step 1. Source bundle intake

Use four public files from the 2025 bundle:
- `Leases.csv`
- `Price and Availability Data.csv`
- `Major Market Occupancy Data-revised.csv`
- `Unemployment.csv`

The analysis script downloads these files when they are not already present in `data/raw/`.

See:
- `source_bundle_inventory.csv`
- `../scripts/analyze_public_bundle.py`

## Step 2. Schema audit

The first pass is structural, not narrative.

Questions to answer:
- What is the grain of each file?
- Which columns are needed for filtering, joins, and period labels?
- Which market names do not line up across files?
- Which fields can support a client recommendation, not just a chart?

The reusable starter scripts in `../../analysis/` are the same pattern you would use on a live challenge dataset.

## Step 3. Market-name normalization

The public bundle uses inconsistent market names across files.

Examples:
- `Dallas/Ft Worth` vs `Dallas-Ft. Worth`
- `South Bay/San Jose` vs `South Bay`
- `Washington D.C.` vs `Washington DC`
- `Chicago` vs `Downtown Chicago`

The normalization layer makes the joins stable before any charting starts.

See:
- `join_map.csv`
- `../scripts/analyze_public_bundle.py` `PRICE_MARKET_MAP`

## Step 4. Period labeling

Every lease and market-context record is mapped into one of three periods:
- `Pre-COVID`
- `Shock`
- `Recovery`

This creates a stable comparison frame instead of chasing monthly volatility.

## Step 5. Sector filtering and feature construction

The story is built on three target sectors:
- `Finance`
- `Tech`
- `Legal`

For large leases only (`10,000+ SF`), the script builds:
- lease count
- leased square footage
- average deal size
- Class A share
- CBD share
- recovery index
- shock index
- Class A change
- CBD change

See:
- `feature_construction.csv`
- `../data/derived/sector_recovery_by_market.csv`

## Step 6. Market-context joins

Transaction evidence is joined to broader market context:
- average occupancy
- availability change
- rent change
- leasing change

This is the bridge between transaction-level signal and city-level conditions.

See:
- `join_map.csv`
- `../data/derived/market_context_summary.csv`
- `../data/derived/focus_market_story_table.csv`

## Step 7. Recommendation rules

The output is not just descriptive. It resolves into a recommendation class:
- `Recommit to premium Class A supply`
- `Use selective expansion and negotiate hard`
- `Treat as tenant-leverage market`

The rules are intentionally simple and explainable.

See:
- `recommendation_rules.csv`
- `../data/derived/client_advice_matrix.csv`

## Step 8. Charts to story

The story deck does not start from "interesting charts." It starts from one claim, then assigns each chart one job.

See:
- `chart_claim_map.csv`
- `../reports/2025_storytelling_walkthrough.md`
- `../reports/2025_story_demo_talk_track.md`

## What a new team should copy tomorrow

1. Audit structure before debating insights.
2. Normalize join keys early.
3. Define periods once and reuse them everywhere.
4. Build reusable derived tables before making charts.
5. Turn every chart into a claim with a clear business implication.
6. End with a recommendation rule, not a generic summary.
