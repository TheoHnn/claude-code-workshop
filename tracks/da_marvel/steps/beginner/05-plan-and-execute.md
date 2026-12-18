<!-- Generated from authoring/steps_src/beginner/05-plan-and-execute.md — edit the template, not this file. -->
# Step 5 — Plan first, then build

> ⏱ ~12 min · Marvel — MCU Report · Level: beginner

## 🎯 Objective
Build the **first version of the report**: at least 3 business queries in `sql/` and a report with KPI cards (total box office, number of films, number of characters, share of characters alive) and at least one chart.
Use **plan mode**: Claude proposes, you review and correct, then it executes.

## 🧠 Claude Code concept
**Plan mode** (`Shift+Tab` until you see *plan mode*) lets Claude explore and propose a plan **without changing anything**. You can amend the plan, ask questions, then approve it.

Then, while Claude works:
- each edit shows a **diff** — read it before accepting;
- *accept edits* mode (`Shift+Tab`) stops asking for each file — use it only once you trust the plan;
- `Esc` interrupts at any time; `Esc Esc` rewinds.

## ❓ Guiding questions
1. What did the plan include that you did not ask for? What did it miss?
2. Which choices did Claude make **for** you (KPI definitions, chart type, formatting)? Do you agree with them?
3. Did you read every diff? Which one would you have written differently?
4. Does `uv run python src/build_report.py` work at the end?

## 💬 Prompt tip
❌ Weak: `make the report`

✅ Strong (in plan mode): `Plan the first report: 3 SQL files in sql/ (KPIs, box office by phase, top 10 films), 4 KPI cards (total box office, number of films, number of characters, % alive) and one Plotly chart in output/report.html, following the conventions in CLAUDE.md. Show me the plan and each KPI definition before writing code.`
## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Press `Shift+Tab` until the status line shows plan mode. Answer Claude's questions, then ask for changes **before** approving: "replace X by Y", "add Z to the plan".
</details>

<details><summary>💡 Hint 2</summary>

If the run fails, paste the error and ask Claude to fix it — and to explain the cause in one sentence. Do not accept a fix you don't understand.
</details>

<details><summary>✅ Solution</summary>

`tracks/da_marvel/solutions/beginner/step-05/SOLUTION.md` — or `uv run workshop.py skip --step 5`.
</details>

## ✅ Done when
- [ ] At least 3 queries in `sql/`
- [ ] `uv run python src/build_report.py` writes `output/report.html` with KPI cards and a chart (open it!)
- [ ] You read every diff before accepting it
- [ ] Committed (e.g. `feat(report): add KPIs and box office chart`)

## 🚀 Going further
Ask Claude: *"What would you test or check next, and why?"* Keep the answer — you will need it in the next step.
