<!-- Generated from authoring/solutions_src/beginner/step-06.md — edit the template, not this file. -->
# Solution — Step 6: It runs. Is it right?

> ⚠️ Spoilers: this file lists the hidden data issues.

## Prompts used
```
Act as a sceptical analyst reviewing this report before the board. For each KPI, recompute it another way with SQL you show me, check min/max and distinct values of every column used, and compare with what you know about the MCU. Report every anomaly with numbers. Don't fix anything yet.
```
```
What other problems of the same family could exist in this data? Check them.
```
```
Fix issues 1 to N. Keep the raw data untouched, comment every cleaning rule in the code, re-run uv run python src/build_report.py, and document each issue in docs/IMPROVEMENT.md (what, how found, impact, fix).
```

## What was hidden
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| 7 films with box office in **millions** (`2799.4`) | `ORDER BY box_office` ascending | Total **$26.4B instead of $31.6B** |
| 2 films duplicated under a variant title | 37 films instead of 35; same release date | Inflated count and totals |
| Duplicate character rows | `COUNT(*)` vs `COUNT(DISTINCT page_id)` | 164 characters counted twice |
| `ALIVE` spelled 7 ways | `GROUP BY ALIVE` | % alive wrong (73% vs 77%) |
| `Year` float with NULLs | Schema (DOUBLE) | Silent NULL handling |

Fix: `files/sql/views/` (cleaned views), queries rewritten on `*_clean` views, `build_report.py` loads the views.

## Why it works
- "Sceptical reviewer" changes Claude's goal from *pleasing you* to *finding problems*.
- Asking for SQL / code you can read turns opinions into evidence.
- Diagnose first, fix second: you decide what changes.

## Common pitfalls
- Asking "is it correct?" — Claude says yes.
- Letting Claude "fix" a failing test by deleting or loosening it.
- Fixing the symptom in one query instead of cleaning once, upstream.
