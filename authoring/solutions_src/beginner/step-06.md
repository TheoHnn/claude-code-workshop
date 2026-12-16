# Solution — Step 6: It runs. Is it right?

> ⚠️ Spoilers: this file lists the hidden data issues.

## Prompts used
{% if track.short == "de" %}
```
Act as a sceptical data reviewer. For each silver model, compare it with its bronze source using SQL you show me: row counts, distinct keys, NULLs introduced by casts, distinct values of categorical columns, min/max of dates and amounts. Report every anomaly with numbers. Don't fix anything yet.
```
{% elif track.short == "ds" %}
```
Act as a sceptical ML reviewer. Show me: feature importances or coefficients, the accuracy of a dummy baseline, a few training rows, and for each feature whether it is known before the battle starts. Report anything suspicious with numbers. Don't fix anything yet.
```
{% else %}
```
Act as a sceptical analyst reviewing this report before the board. For each KPI, recompute it another way with SQL you show me, check min/max and distinct values of every column used, and compare with what you know about the MCU. Report every anomaly with numbers. Don't fix anything yet.
```
{% endif %}
```
What other problems of the same family could exist in this data? Check them.
```
```
Fix issues 1 to N. Keep the raw data untouched, comment every cleaning rule in the code, re-run {{ track.vars.run_command }}, and document each issue in docs/IMPROVEMENT.md (what, how found, impact, fix).
```

## What was hidden
{% if track.short == "de" %}
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| Bounties as text in 3 formats (`1,500,000`, `300.0M`, `1.25B`) | NULL count after `TRY_CAST` | **536 bounties silently NULL** — dbt was green |
| Duplicated pirates (same id, name in caps or padded) | `COUNT(*)` 3045 vs `COUNT(DISTINCT)` 3000 | Pirates counted twice |
| 17 spellings of 6 sea regions | `GROUP BY sea_region` | Regional totals split |
| Crew ids pointing to unknown crews | `relationships` test | Ghost crews |
| Bounty updates dated 2027–2030 | `MAX(effective_date)` | Wrong latest bounty |

Fix: `files/dbt_project/` (parsing, dedup, `normalize_sea_region` macro, `extract_date` var, 22 tests).
{% elif track.short == "ds" %}
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| **Leakage**: `p1_hp_remaining` > 0 exactly when the first Pokémon wins | Accuracy 0.99 too good; coefficient dominates; known only *after* the battle | Model useless for prediction |
| 150 battles of a Pokémon against itself | `(first == second).sum()` | Noise, biased target |
| Missing `type_2` encoded as empty / `None` / `none` | `value_counts(dropna=False)` | Fake "None" type if types are used |
| Alternate forms share the same `name` | `name.duplicated()` | Wrong joins if joining on name |

Fix: `files/src/train.py` — leakage column dropped explicitly, self-battles removed, stat differences, 5-fold CV vs dummy. Accuracy **0.767** (dummy 0.513).
{% else %}
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| 7 films with box office in **millions** (`2799.4`) | `ORDER BY box_office` ascending | Total **$26.4B instead of $31.6B** |
| 2 films duplicated under a variant title | 37 films instead of 35; same release date | Inflated count and totals |
| Duplicate character rows | `COUNT(*)` vs `COUNT(DISTINCT page_id)` | 164 characters counted twice |
| `ALIVE` spelled 7 ways | `GROUP BY ALIVE` | % alive wrong (73% vs 77%) |
| `Year` float with NULLs | Schema (DOUBLE) | Silent NULL handling |

Fix: `files/sql/views/` (cleaned views), queries rewritten on `*_clean` views, `build_report.py` loads the views.
{% endif %}

## Why it works
- "Sceptical reviewer" changes Claude's goal from *pleasing you* to *finding problems*.
- Asking for SQL / code you can read turns opinions into evidence.
- Diagnose first, fix second: you decide what changes.

## Common pitfalls
- Asking "is it correct?" — Claude says yes.
- Letting Claude "fix" a failing test by deleting or loosening it.
- Fixing the symptom in one query instead of cleaning once, upstream.
