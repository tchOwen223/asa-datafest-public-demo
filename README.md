# ASA DataFest Public Demo

This repo is a clean, public-safe demonstration of a reusable DataFest workflow.

It has three jobs:
- recreate a high-signal retrospective from the public 2025 source bundle
- show the full process from source intake to client recommendation
- provide reusable templates for team operations, questionnaire-based role assignment, and story-first slide building

## Quick Start

### 2025 retrospective analysis

Install the Python dependencies first:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Then run:

```bash
python3 retrospective_2025/scripts/analyze_public_bundle.py
```

This rebuilds the 2025 derived tables and charts from the public source bundle.

### 2025 story deck

```bash
cd slides
npm install
npm run build
```

This builds the editable PowerPoint story deck and appendix deck from JavaScript.

### Questionnaire scoring demo

```bash
bash scripts/run_role_pipeline.sh questionnaire/dummy_responses.csv
```

This writes example role scores into `questionnaire/results/`.

## Main Entry Points

- `retrospective_2025/`: public-bundle analysis, charts, process walkthrough, and story reports
- `slides/`: editable judge-facing rehearsal deck and appendix deck
- `analysis/`: lightweight R and Python starter scripts for audit and quality checks
- `questionnaire/`: friendly role-check-in form spec, dummy responses, and normalized schema
- `scripts/`: deterministic role scoring pipeline
- `team_infra/`: reusable operating templates for a five-person analytics sprint
- `docs/`: chart review and evidence-building templates

## What To Read First

1. `retrospective_2025/process/PROCESS_WALKTHROUGH.md`
2. `retrospective_2025/reports/2025_insight_shortlist.md`
3. `retrospective_2025/reports/2025_story_demo_talk_track.md`
4. `slides/README.md`

## Public Scope

This public repo is intentionally limited to:
- the 2025 public rehearsal bundle
- sanitized role-assignment templates
- generic team infrastructure
- presentation and storytelling assets that are safe to share

It does not include any private competition data, live questionnaire links, or live-event operating notes.
