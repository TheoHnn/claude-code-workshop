<!-- Generated from authoring/steps_src/beginner/05-plan-and-execute.md — edit the template, not this file. -->
# Step 5 — Plan first, then build

> ⏱ ~12 min · Pokémon — Battle Predictor · Level: beginner

## 🎯 Objective
Build a first **baseline**: an exploration script (`src/eda.py`) that saves at least one figure to `reports/figures/`, and a training script (`src/train.py`) that trains a simple model and saves its accuracy to `reports/metrics.json`.
Use **plan mode**: Claude proposes, you review and correct, then it executes.

## 🧠 Claude Code concept
**Plan mode** (`Shift+Tab` until you see *plan mode*) lets Claude explore and propose a plan **without changing anything**. You can amend the plan, ask questions, then approve it.

Then, while Claude works:
- each edit shows a **diff** — read it before accepting;
- *accept edits* mode (`Shift+Tab`) stops asking for each file — use it only once you trust the plan;
- `Esc` interrupts at any time; `Esc Esc` rewinds.

## ❓ Guiding questions
1. What did the plan include that you did not ask for? What did it miss?
2. Which choices did Claude make **for** you (features, model, split, metric)? Do you agree with them?
3. Did you read every diff? Which one would you have written differently?
4. Does `uv run python src/train.py` work at the end?

## 💬 Prompt tip
❌ Weak: `train a model`

✅ Strong (in plan mode): `Plan a baseline: src/eda.py (data summary + 2 figures saved in reports/figures/), and src/train.py (features from both Pokémon's stats, logistic regression, accuracy on a hold-out set saved to reports/metrics.json as {"accuracy": ...}). Show me the plan and the list of features before writing code.`
## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Press `Shift+Tab` until the status line shows plan mode. Answer Claude's questions, then ask for changes **before** approving: "replace X by Y", "add Z to the plan".
</details>

<details><summary>💡 Hint 2</summary>

If the run fails, paste the error and ask Claude to fix it — and to explain the cause in one sentence. Do not accept a fix you don't understand.
</details>

<details><summary>✅ Solution</summary>

`tracks/ds_pokemon/solutions/beginner/step-05/SOLUTION.md` — or `uv run workshop.py skip --step 5`.
</details>

## ✅ Done when
- [ ] `uv run python src/eda.py` saves at least one figure in `reports/figures/`
- [ ] `uv run python src/train.py` prints an accuracy and writes `reports/metrics.json`
- [ ] You read every diff before accepting it
- [ ] Committed (e.g. `feat(model): add EDA and baseline model`)

## 🚀 Going further
Ask Claude: *"What would you test or check next, and why?"* Keep the answer — you will need it in the next step.
