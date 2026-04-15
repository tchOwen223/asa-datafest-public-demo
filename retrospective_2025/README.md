# 2025 Retrospective

This module recreates a high-signal retrospective analysis from the public 2025 DataFest source bundle.

## Purpose
- Find reusable patterns from last year's challenge.
- Stress-test a real end-to-end workflow on public data.
- Produce a story, supporting tables, and chart-ready outputs that can guide the 2026 team.

## What lives here
- `scripts/`: reproducible analysis code.
- `data/raw/`: downloaded public source files, ignored by Git.
- `data/derived/`: reproducible summary tables.
- `charts/`: chart outputs used in the retrospective story.
- `process/`: step-by-step walkthrough of the analytical pipeline.
- `reports/`: insight shortlist, story walkthrough, and extensions.

## Run

Install the Python dependencies first:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r ../requirements.txt
```

Then run:

```bash
python3 retrospective_2025/scripts/analyze_public_bundle.py
```

## Main claim
- The strongest reusable lesson from the 2025 public bundle is that office recovery was not a single national rebound.
- It behaved like a sorting process: finance and legal demand recovered through premium, often CBD-heavy, Class A leasing in selected gateway markets, while tech demand stayed more selective and market-dependent.
- Swipe-based occupancy and leasing demand were related, but not interchangeable. Markets with similarly weak occupancy could produce very different leasing outcomes.

## Read This Next
- `process/PROCESS_WALKTHROUGH.md`
- `reports/2025_insight_shortlist.md`
- `reports/2025_storytelling_walkthrough.md`
- `reports/2025_story_demo_talk_track.md`
