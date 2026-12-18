<!-- Generated from authoring/steps_src/beginner/06-verify.md — edit the template, not this file. -->
# Step 6 — It runs. Is it right?

> ⏱ ~8 min · Pokémon — Battle Predictor · Level: beginner

## 🎯 Objective
Your model has a score. Now **prove it is correct** — or find out it isn't. Fix what you find and document every issue in `docs/IMPROVEMENT.md`.

## 🧠 Claude Code concept
Claude is fast and confident — including when it is wrong. A green run only proves that the code runs. **You** own the result.

Ways to make Claude verify instead of reassure:
- ask for **independent checks**: the same number computed another way;
- ask it to **attack its own work**: *"act as a sceptical reviewer and try to prove these results wrong"*;
- ask for **evidence**, not opinions: queries, counts, outputs you can read;
- check against **what you know** of the domain.

## ❓ Guiding questions
1. Battles have a random part. Is your accuracy **plausible** for such a problem?
2. Which feature contributes most to the prediction? Could you know its value **before** the battle?
3. Look at a few rows of the training data. Anything odd (degenerate battles, strange values)?
4. What would a model that always predicts "first Pokémon wins" score?

## 💬 Prompt tip
❌ Weak: `is everything correct?` (Claude will say yes.)

✅ Strong: `Act as a sceptical ML reviewer. Show me: feature importances or coefficients, the accuracy of a dummy baseline, a few training rows, and for each feature whether it is known before the battle starts. Report anything suspicious with numbers. Don't fix anything yet.`
Separating **diagnose** from **fix** keeps you in control of what changes.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

If the accuracy is above ~95% on a game with randomness, something is giving the answer away. Look at what each column of `combats.csv` means.</details>

<details><summary>💡 Hint 2</summary>

There is more than one issue. When you find one, ask Claude: *"what other problems of the same family could exist in this data?"*
</details>

<details><summary>✅ Solution</summary>

`tracks/ds_pokemon/solutions/beginner/step-06/SOLUTION.md` — or `uv run workshop.py skip --step 6`. Ask your facilitator if you want the full list.
</details>

## ✅ Done when
- [ ] At least **2 issues** found, fixed, and described in `docs/IMPROVEMENT.md` (what, how found, impact, fix)
- [ ] `uv run python src/train.py` still works and the accuracy is plausible
- [ ] Committed (e.g. `fix(model): ...`)

## 🚀 Going further
Add a check in `train.py` that fails if a forbidden column is used as a feature.