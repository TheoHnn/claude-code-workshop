# Step 6 — It runs. Is it right?

> ⏱ ~8 min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
Your {% if track.short == "de" %}pipeline is green{% elif track.short == "ds" %}model has a score{% else %}report has numbers{% endif %}. Now **prove it is correct** — or find out it isn't. Fix what you find and document every issue in `docs/IMPROVEMENT.md`.

## 🧠 Claude Code concept
Claude is fast and confident — including when it is wrong. A green run only proves that the code runs. **You** own the result.

Ways to make Claude verify instead of reassure:
- ask for **independent checks**: the same number computed another way;
- ask it to **attack its own work**: *"act as a sceptical reviewer and try to prove these results wrong"*;
- ask for **evidence**, not opinions: queries, counts, outputs you can read;
- check against **what you know** of the domain.

## ❓ Guiding questions
{% if track.short == "de" %}
1. How many rows go into each silver model, and how many come out? Is every difference explained?
2. What happens to a value that `CAST` / `TRY_CAST` cannot read? How many of those are there?
3. Is every key really unique? Is every category value one you expect?
4. Would you sign the bounty totals per region in front of the Marine admirals?
{% elif track.short == "ds" %}
1. Battles have a random part. Is your accuracy **plausible** for such a problem?
2. Which feature contributes most to the prediction? Could you know its value **before** the battle?
3. Look at a few rows of the training data. Anything odd (degenerate battles, strange values)?
4. What would a model that always predicts "first Pokémon wins" score?
{% else %}
1. How many MCU films are there, really? Does your report agree?
2. Look at the smallest and largest box office values. Do they make sense?
3. How many distinct values does each category you count have? Are they all different things?
4. Would you present these KPIs to the S.H.I.E.L.D. board without checking them?
{% endif %}

## 💬 Prompt tip
❌ Weak: `is everything correct?` (Claude will say yes.)

✅ Strong: {% if track.short == "de" %}`Act as a sceptical data reviewer. For each silver model, compare it with its bronze source using SQL you show me: row counts, distinct keys, NULLs introduced by casts, distinct values of categorical columns, min/max of dates and amounts. Report every anomaly with numbers. Don't fix anything yet.`{% elif track.short == "ds" %}`Act as a sceptical ML reviewer. Show me: feature importances or coefficients, the accuracy of a dummy baseline, a few training rows, and for each feature whether it is known before the battle starts. Report anything suspicious with numbers. Don't fix anything yet.`{% else %}`Act as a sceptical analyst reviewing this report before the board. For each KPI, recompute it another way with SQL you show me, check min/max and distinct values of every column used, and compare with what you know about the MCU. Report every anomaly with numbers. Don't fix anything yet.`{% endif %}

Separating **diagnose** from **fix** keeps you in control of what changes.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

{% if track.short == "de" %}Compare `COUNT(*)` and `COUNT(DISTINCT key)`, and count the NULLs created by casts. Then `GROUP BY` every text column with few values.{% elif track.short == "ds" %}If the accuracy is above ~95% on a game with randomness, something is giving the answer away. Look at what each column of `combats.csv` means.{% else %}Sort films by box office ascending. Count films and compare with the real number of MCU films released up to 2025.{% endif %}
</details>

<details><summary>💡 Hint 2</summary>

There is more than one issue. When you find one, ask Claude: *"what other problems of the same family could exist in this data?"*
</details>

<details><summary>✅ Solution</summary>

`tracks/{{ track.id }}/solutions/{{ level }}/step-06/SOLUTION.md` — or `uv run workshop.py skip --step 6`. Ask your facilitator if you want the full list.
</details>

## ✅ Done when
- [ ] At least **2 issues** found, fixed, and described in `docs/IMPROVEMENT.md` (what, how found, impact, fix)
- [ ] `{{ track.vars.run_command }}` still works{% if track.short == "ds" %} and the accuracy is plausible{% endif %}

- [ ] Committed (e.g. `fix({% if track.short == "de" %}silver{% elif track.short == "ds" %}model{% else %}report{% endif %}): ...`)

## 🚀 Going further
{% if track.short == "de" %}Turn each issue into a dbt test so it can never come back silently.{% elif track.short == "ds" %}Add a check in `train.py` that fails if a forbidden column is used as a feature.{% else %}Add a "Data quality" section to the report explaining what was cleaned.{% endif %}
