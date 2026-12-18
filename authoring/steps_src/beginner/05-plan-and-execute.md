# Step 5 — Plan first, then build

> ⏱ ~12 min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
{% if track.short == "de" %}
Build the **silver layer**: one typed model per bronze table (`silver_crews`, `silver_characters`, `silver_bounty_history`) with basic dbt tests, and a green `dbt build`.
{% elif track.short == "ds" %}
Build a first **baseline**: an exploration script (`src/eda.py`) that saves at least one figure to `reports/figures/`, and a training script (`src/train.py`) that trains a simple model and saves its accuracy to `reports/metrics.json`.
{% else %}
Build the **first version of the report**: at least 3 business queries in `sql/` and a report with KPI cards (total box office, number of films, number of characters, share of characters alive) and at least one chart.
{% endif %}
Use **plan mode**: Claude proposes, you review and correct, then it executes.

## 🧠 Claude Code concept
**Plan mode** (`Shift+Tab` until you see *plan mode*) lets Claude explore and propose a plan **without changing anything**. You can amend the plan, ask questions, then approve it.

Then, while Claude works:
- each edit shows a **diff** — read it before accepting;
- *accept edits* mode (`Shift+Tab`) stops asking for each file — use it only once you trust the plan;
- `Esc` interrupts at any time; `Esc Esc` rewinds.

## ❓ Guiding questions
1. What did the plan include that you did not ask for? What did it miss?
2. Which choices did Claude make **for** you ({% if track.short == "de" %}types, test selection, how to handle values that don't cast{% elif track.short == "ds" %}features, model, split, metric{% else %}KPI definitions, chart type, formatting{% endif %})? Do you agree with them?
3. Did you read every diff? Which one would you have written differently?
4. Does `{{ track.vars.run_command }}` work at the end?

## 💬 Prompt tip
❌ Weak: `{% if track.short == "de" %}do the silver layer{% elif track.short == "ds" %}train a model{% else %}make the report{% endif %}`

✅ Strong (in plan mode): {% if track.short == "de" %}`Plan the silver layer: one model per bronze table, explicit types for every column, SQL conventions from CLAUDE.md, and tests in models/silver/_silver.yml (unique + not_null on keys at least). Show me the plan and the column types before writing anything. Done = dbt build green.`{% elif track.short == "ds" %}`Plan a baseline: src/eda.py (data summary + 2 figures saved in reports/figures/), and src/train.py (features from both Pokémon's stats, logistic regression, accuracy on a hold-out set saved to reports/metrics.json as {"accuracy": ...}). Show me the plan and the list of features before writing code.`{% else %}`Plan the first report: 3 SQL files in sql/ (KPIs, box office by phase, top 10 films), 4 KPI cards (total box office, number of films, number of characters, % alive) and one Plotly chart in output/report.html, following the conventions in CLAUDE.md. Show me the plan and each KPI definition before writing code.`{% endif %}

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Press `Shift+Tab` until the status line shows plan mode. Answer Claude's questions, then ask for changes **before** approving: "replace X by Y", "add Z to the plan".
</details>

<details><summary>💡 Hint 2</summary>

If the run fails, paste the error and ask Claude to fix it — and to explain the cause in one sentence. Do not accept a fix you don't understand.
</details>

<details><summary>✅ Solution</summary>

`tracks/{{ track.id }}/solutions/{{ level }}/step-05/SOLUTION.md` — or `uv run workshop.py skip --step 5`.
</details>

## ✅ Done when
{% if track.short == "de" %}
- [ ] 3 silver models + `_silver.yml` with tests
- [ ] `cd dbt_project && uv run dbt build` is green
{% elif track.short == "ds" %}
- [ ] `uv run python src/eda.py` saves at least one figure in `reports/figures/`
- [ ] `uv run python src/train.py` prints an accuracy and writes `reports/metrics.json`
{% else %}
- [ ] At least 3 queries in `sql/`
- [ ] `uv run python src/build_report.py` writes `output/report.html` with KPI cards and a chart (open it!)
{% endif %}
- [ ] You read every diff before accepting it
- [ ] Committed (e.g. `{% if track.short == "de" %}feat(silver): add typed silver models{% elif track.short == "ds" %}feat(model): add EDA and baseline model{% else %}feat(report): add KPIs and box office chart{% endif %}`)

## 🚀 Going further
Ask Claude: *"What would you test or check next, and why?"* Keep the answer — you will need it in the next step.
