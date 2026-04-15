# Questionnaire + Role Scoring

This package turns a friendly team role check-in into deterministic role scores.

## Files

- `google_form_build_spec.md`: plain-English form structure for a five-person team
- `normalized_response_schema.csv`: stable CSV header for exports
- `dummy_responses.csv`: sample teammates for dry runs
- `../scripts/score_roles.py`: deterministic scoring script
- `../prompts/chatgpt_pro_prompt_pack.md`: optional narrative layer for a second-pass summary

## Suggested Workflow

1. Build a form from `google_form_build_spec.md`.
2. Export responses into a CSV that matches `normalized_response_schema.csv`.
3. Run:

```bash
bash scripts/run_role_pipeline.sh questionnaire/dummy_responses.csv
```

4. Review the deterministic role scores.
5. If needed, use the prompt pack to generate a short captain-facing summary from sanitized outputs.

## Current Role Names

- `Team Lead and Coordinator`
- `Data Cleaning and Quality Check`
- `Insight Finding and Data Exploration`
- `Charts and Storytelling`
- `Presentation and Delivery`

## Public Guardrail

This repo keeps only the reusable template and scoring logic. Do not store live form links or real teammate responses here unless you explicitly want them public.
