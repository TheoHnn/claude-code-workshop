# Solution — Step 5: Plan, then build

## Prompts used
`Shift+Tab` until *plan mode*, then:
{% if track.short == "de" %}
```
Plan the silver layer: one model per bronze table, explicit types for every column, SQL conventions from CLAUDE.md, and tests in models/silver/_silver.yml (unique + not_null on keys at least). Show me the plan and the column types before writing anything. Done = dbt build green.
```
{% elif track.short == "ds" %}
```
Plan a baseline: src/eda.py (data summary + 2 figures saved in reports/figures/), and src/train.py (features from both Pokémon's stats, logistic regression, accuracy on a hold-out set saved to reports/metrics.json as {"accuracy": ...}). Show me the plan and the list of features before writing code.
```
{% else %}
```
Plan the first report: 3 SQL files in sql/ (KPIs, box office by phase, top 10 films), 4 KPI cards (total box office, number of films, number of characters, % alive) and one Plotly chart in output/report.html, following the conventions in CLAUDE.md. Show me the plan and each KPI definition before writing code.
```
{% endif %}
Review, amend (*"…"*), approve, then:
```
Run {{ track.vars.run_command }} and fix any error. Explain each fix in one sentence.
```

## What Claude did
{% if track.short == "de" %}
- Proposed `silver_crews`, `silver_characters`, `silver_bounty_history` with `CAST` / `TRY_CAST` and tests on keys.
- `dbt build`: green (11 nodes).
- Result: `files/dbt_project/models/silver/`.
{% elif track.short == "ds" %}
- `src/eda.py`: `describe()`, stat histograms, win rate by speed difference → 2 PNG files.
- `src/train.py`: merged both Pokémon's stats on the battles, kept the other battle columns as features, logistic regression, 80/20 split.
- Accuracy: **~0.99**. Result: `files/src/`.
{% else %}
- 4 SQL files, KPI cards and 2 Plotly charts in `src/build_report.py`.
- Report: **$26.4B** total box office, **37** films, 16,540 characters, 73% alive.
- Result: `files/sql/` and `files/src/build_report.py`.
{% endif %}

## Why it works
- Plan mode separates **thinking** from **doing**: you correct the approach when it is cheap.
- Asking for the column types / features / KPI definitions *in the plan* exposes Claude's assumptions before they become code.

## ⚠️ Not done yet
This result **runs** — that does not make it **right**. Keep it as is and go to Step 6.

## Common pitfalls
- Approving the plan without reading it.
- Switching to *accept edits* too early, then not reading what changed.
- Accepting an error fix you don't understand (e.g. a test deleted to make the build green).

## Variants
- `/plan` or starting Claude with `claude --permission-mode plan`.
- Ask for the plan as a checklist in a file (`docs/plan.md`) to keep track across sessions.
