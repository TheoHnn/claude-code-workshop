<!-- Generated from authoring/solutions_src/beginner/step-06.md — edit the template, not this file. -->
# Solution — Step 6: It runs. Is it right?

> ⚠️ Spoilers: this file lists the hidden data issues.

## Prompts used
```
Act as a sceptical data reviewer. For each silver model, compare it with its bronze source using SQL you show me: row counts, distinct keys, NULLs introduced by casts, distinct values of categorical columns, min/max of dates and amounts. Report every anomaly with numbers. Don't fix anything yet.
```
```
What other problems of the same family could exist in this data? Check them.
```
```
Fix issues 1 to N. Keep the raw data untouched, comment every cleaning rule in the code, re-run cd dbt_project && uv run dbt build, and document each issue in docs/IMPROVEMENT.md (what, how found, impact, fix).
```

## What was hidden
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| Bounties as text in 3 formats (`1,500,000`, `300.0M`, `1.25B`) | NULL count after `TRY_CAST` | **536 bounties silently NULL** — dbt was green |
| Duplicated pirates (same id, name in caps or padded) | `COUNT(*)` 3045 vs `COUNT(DISTINCT)` 3000 | Pirates counted twice |
| 17 spellings of 6 sea regions | `GROUP BY sea_region` | Regional totals split |
| Crew ids pointing to unknown crews | `relationships` test | Ghost crews |
| Bounty updates dated 2027–2030 | `MAX(effective_date)` | Wrong latest bounty |

Fix: `files/dbt_project/` (parsing, dedup, `normalize_sea_region` macro, `extract_date` var, 22 tests).

## Why it works
- "Sceptical reviewer" changes Claude's goal from *pleasing you* to *finding problems*.
- Asking for SQL / code you can read turns opinions into evidence.
- Diagnose first, fix second: you decide what changes.

## Common pitfalls
- Asking "is it correct?" — Claude says yes.
- Letting Claude "fix" a failing test by deleting or loosening it.
- Fixing the symptom in one query instead of cleaning once, upstream.
