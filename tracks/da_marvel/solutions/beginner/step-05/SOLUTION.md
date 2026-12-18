<!-- Generated from authoring/solutions_src/beginner/step-05.md — edit the template, not this file. -->
# Solution — Step 5: Plan, then build

## Prompts used
`Shift+Tab` until *plan mode*, then:
```
Plan the first report: 3 SQL files in sql/ (KPIs, box office by phase, top 10 films), 4 KPI cards (total box office, number of films, number of characters, % alive) and one Plotly chart in output/report.html, following the conventions in CLAUDE.md. Show me the plan and each KPI definition before writing code.
```
Review, amend (*"…"*), approve, then:
```
Run uv run python src/build_report.py and fix any error. Explain each fix in one sentence.
```

## What Claude did
- 4 SQL files, KPI cards and 2 Plotly charts in `src/build_report.py`.
- Report: **$26.4B** total box office, **37** films, 16,540 characters, 73% alive.
- Result: `files/sql/` and `files/src/build_report.py`.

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
