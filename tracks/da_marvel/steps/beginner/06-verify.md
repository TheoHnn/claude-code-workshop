<!-- Generated from authoring/steps_src/beginner/06-verify.md — edit the template, not this file. -->
# Step 6 — It runs. Is it right?

> ⏱ ~8 min · Marvel — MCU Report · Level: beginner

## 🎯 Objective
Your report has numbers. Now **prove it is correct** — or find out it isn't. Fix what you find and document every issue in `docs/IMPROVEMENT.md`.

## 🧠 Claude Code concept
Claude is fast and confident — including when it is wrong. A green run only proves that the code runs. **You** own the result.

Ways to make Claude verify instead of reassure:
- ask for **independent checks**: the same number computed another way;
- ask it to **attack its own work**: *"act as a sceptical reviewer and try to prove these results wrong"*;
- ask for **evidence**, not opinions: queries, counts, outputs you can read;
- check against **what you know** of the domain.

## ❓ Guiding questions
1. How many MCU films are there, really? Does your report agree?
2. Look at the smallest and largest box office values. Do they make sense?
3. How many distinct values does each category you count have? Are they all different things?
4. Would you present these KPIs to the S.H.I.E.L.D. board without checking them?

## 💬 Prompt tip
❌ Weak: `is everything correct?` (Claude will say yes.)

✅ Strong: `Act as a sceptical analyst reviewing this report before the board. For each KPI, recompute it another way with SQL you show me, check min/max and distinct values of every column used, and compare with what you know about the MCU. Report every anomaly with numbers. Don't fix anything yet.`
Separating **diagnose** from **fix** keeps you in control of what changes.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Sort films by box office ascending. Count films and compare with the real number of MCU films released up to 2025.</details>

<details><summary>💡 Hint 2</summary>

There is more than one issue. When you find one, ask Claude: *"what other problems of the same family could exist in this data?"*
</details>

<details><summary>✅ Solution</summary>

`tracks/da_marvel/solutions/beginner/step-06/SOLUTION.md` — or `uv run workshop.py skip --step 6`. Ask your facilitator if you want the full list.
</details>

## ✅ Done when
- [ ] At least **2 issues** found, fixed, and described in `docs/IMPROVEMENT.md` (what, how found, impact, fix)
- [ ] `uv run python src/build_report.py` still works
- [ ] Committed (e.g. `fix(report): ...`)

## 🚀 Going further
Add a "Data quality" section to the report explaining what was cleaned.