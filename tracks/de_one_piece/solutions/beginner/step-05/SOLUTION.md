<!-- Generated from authoring/solutions_src/beginner/step-05.md — edit the template, not this file. -->
# Solution — Step 5: Plan, then build

## Prompts used
`Shift+Tab` until *plan mode*, then:
```
Plan the silver layer: one model per bronze table, explicit types for every column, SQL conventions from CLAUDE.md, and tests in models/silver/_silver.yml (unique + not_null on keys at least). Show me the plan and the column types before writing anything. Done = dbt build green.
```
Review, amend (*"…"*), approve, then:
```
Run cd dbt_project && uv run dbt build and fix any error. Explain each fix in one sentence.
```

## What Claude did
- Proposed `silver_crews`, `silver_characters`, `silver_bounty_history` with `CAST` / `TRY_CAST` and tests on keys.
- `dbt build`: green (11 nodes).
- Result: `files/dbt_project/models/silver/`.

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
