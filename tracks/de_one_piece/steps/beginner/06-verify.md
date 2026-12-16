<!-- Generated from authoring/steps_src/beginner/06-verify.md — edit the template, not this file. -->
# Step 6 — It runs. Is it right?

> ⏱ ~8 min · One Piece — Marine Intelligence Pipeline · Level: beginner

## 🎯 Objective
Your pipeline is green. Now **prove it is correct** — or find out it isn't. Fix what you find and document every issue in `docs/IMPROVEMENT.md`.

## 🧠 Claude Code concept
Claude is fast and confident — including when it is wrong. A green run only proves that the code runs. **You** own the result.

Ways to make Claude verify instead of reassure:
- ask for **independent checks**: the same number computed another way;
- ask it to **attack its own work**: *"act as a sceptical reviewer and try to prove these results wrong"*;
- ask for **evidence**, not opinions: queries, counts, outputs you can read;
- check against **what you know** of the domain.

## ❓ Guiding questions
1. How many rows go into each silver model, and how many come out? Is every difference explained?
2. What happens to a value that `CAST` / `TRY_CAST` cannot read? How many of those are there?
3. Is every key really unique? Is every category value one you expect?
4. Would you sign the bounty totals per region in front of the Marine admirals?

## 💬 Prompt tip
❌ Weak: `is everything correct?` (Claude will say yes.)

✅ Strong: `Act as a sceptical data reviewer. For each silver model, compare it with its bronze source using SQL you show me: row counts, distinct keys, NULLs introduced by casts, distinct values of categorical columns, min/max of dates and amounts. Report every anomaly with numbers. Don't fix anything yet.`
Separating **diagnose** from **fix** keeps you in control of what changes.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Compare `COUNT(*)` and `COUNT(DISTINCT key)`, and count the NULLs created by casts. Then `GROUP BY` every text column with few values.</details>

<details><summary>💡 Hint 2</summary>

There is more than one issue. When you find one, ask Claude: *"what other problems of the same family could exist in this data?"*
</details>

<details><summary>✅ Solution</summary>

`tracks/de_one_piece/solutions/beginner/step-06/SOLUTION.md` — or `uv run workshop.py skip --step 6`. Ask your facilitator if you want the full list.
</details>

## ✅ Done when
- [ ] At least **2 issues** found, fixed, and described in `docs/IMPROVEMENT.md` (what, how found, impact, fix)
- [ ] `cd dbt_project && uv run dbt build` still works
- [ ] Committed (e.g. `fix(silver): ...`)

## 🚀 Going further
Turn each issue into a dbt test so it can never come back silently.