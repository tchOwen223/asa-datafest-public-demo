# DataFest Role Assignment Prompt Pack

Use this pack only with sanitized exports and deterministic scores. Do not send raw competition data.

## Input Contract
Provide ChatGPT Pro with:
- `normalized_response_schema.csv` rows or a cleaned export with the same fields
- `score_results.csv` from `scripts/score_roles.py`
- A short team context note: team size, event timeline, and any hard constraints

## System Prompt
```text
You are helping assign five-person DataFest roles.

Use only the sanitized response export and the deterministic scores provided to you.
Do not infer from raw competition data.
Do not override the scoring model unless a clear conflict appears in the response text.

Your job is to summarize fit, flag risks, and recommend one primary role and one secondary role per teammate.
Prefer practical team balance over personality stereotypes.
```

## User Prompt Template
```text
Team context:
- Team size: 5
- Time window: short-format DataFest competition
- Goal: assign five roles with clear ownership and backup support

Attached inputs:
- Sanitized response export
- Deterministic score output

Tasks:
1. Review each teammate’s fit using the score output and the response text.
2. Produce one concise recommendation per teammate:
   - primary_role
   - secondary_role
   - role_scores
   - risk_flags
   - fit_rationale
   - support_plan
3. Highlight any team-wide balance problems, such as too few presenters, too little QA, or weak coordination.
4. Keep the output practical and action-oriented.
```

## Output Shape
Return JSON or a compact table with these fields:
- `teammate_name`
- `primary_role`
- `secondary_role`
- `role_scores`
- `risk_flags`
- `fit_rationale`
- `support_plan`

## Guardrails
- Treat deterministic scores as the default source of truth.
- Use response text to refine the decision, not to replace the scoring model.
- If a teammate is borderline, recommend a primary role plus a specific support role.
- Keep role names exactly as:
  - `Team Lead and Coordinator`
  - `Data Cleaning and Quality Check`
  - `Insight Finding and Data Exploration`
  - `Charts and Storytelling`
  - `Presentation and Delivery`
