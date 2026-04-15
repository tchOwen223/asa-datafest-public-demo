# External Data Extensions

Use these when the 2026 challenge benefits from public context beyond the core bundle.

## Priority 1

### Bureau of Labor Statistics
- Use for local unemployment, employment, industry payrolls, and wage context.
- Best for explaining whether demand shifts line up with labor-market strength.
- Merge level: state, metro, or county depending on availability.
- Suggested use:
  - compare leasing recovery to labor-market recovery
  - separate sector demand from macro conditions
- Official entry points:
  - Local Area Unemployment Statistics
  - Current Employment Statistics
  - Quarterly Census of Employment and Wages

### Census / ACS
- Use for commute patterns, household growth, educational attainment, and business-location context.
- Best for explaining why specific labor pools or commute geographies attract tenants.
- Merge level: metro, county, tract, or PUMA depending on the question.

## Priority 2

### BEA Regional Data
- Use for metro and state output, income, and industry mix.
- Best for framing whether growth markets are also productivity or income-growth markets.

### FRED
- Use for interest rates, credit conditions, and other macro overlays.
- Best for explaining why timing changed even when the local market story stayed similar.

### data.gov
- Use for federal open data when the challenge needs mobility, weather, transit, permits, or public-sector context.

## How to choose the right external data
- If the team needs macro explanation, start with BLS or BEA.
- If the team needs talent-pool or commute explanation, start with ACS.
- If the team needs timing context, start with FRED.
- If the team needs local operational context, search data.gov.

## Merge Strategy
- Anchor all joins to the quarter if the competition data is quarter-based.
- If the external data is monthly, convert it to quarter average or quarter-end values.
- If the external data is weekly or daily, decide in advance whether to use mean, end-of-quarter, or max.
- Write the rule once in the decision log and use it consistently.

## Guardrails
- Do not add external data just because it exists.
- Add it only if it helps explain, predict, segment, or strengthen a client recommendation.
- Every external data source must answer a specific question that the core bundle cannot answer by itself.
