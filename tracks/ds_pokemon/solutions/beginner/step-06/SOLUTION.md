<!-- Generated from authoring/solutions_src/beginner/step-06.md — edit the template, not this file. -->
# Solution — Step 6: It runs. Is it right?

> ⚠️ Spoilers: this file lists the hidden data issues.

## Prompts used
```
Act as a sceptical ML reviewer. Show me: feature importances or coefficients, the accuracy of a dummy baseline, a few training rows, and for each feature whether it is known before the battle starts. Report anything suspicious with numbers. Don't fix anything yet.
```
```
What other problems of the same family could exist in this data? Check them.
```
```
Fix issues 1 to N. Keep the raw data untouched, comment every cleaning rule in the code, re-run uv run python src/train.py, and document each issue in docs/IMPROVEMENT.md (what, how found, impact, fix).
```

## What was hidden
| Issue | Found with | Impact in Step 5 |
|---|---|---|
| **Leakage**: `p1_hp_remaining` > 0 exactly when the first Pokémon wins | Accuracy 0.99 too good; coefficient dominates; known only *after* the battle | Model useless for prediction |
| 150 battles of a Pokémon against itself | `(first == second).sum()` | Noise, biased target |
| Missing `type_2` encoded as empty / `None` / `none` | `value_counts(dropna=False)` | Fake "None" type if types are used |
| Alternate forms share the same `name` | `name.duplicated()` | Wrong joins if joining on name |

Fix: `files/src/train.py` — leakage column dropped explicitly, self-battles removed, stat differences, 5-fold CV vs dummy. Accuracy **0.767** (dummy 0.513).

## Why it works
- "Sceptical reviewer" changes Claude's goal from *pleasing you* to *finding problems*.
- Asking for SQL / code you can read turns opinions into evidence.
- Diagnose first, fix second: you decide what changes.

## Common pitfalls
- Asking "is it correct?" — Claude says yes.
- Letting Claude "fix" a failing test by deleting or loosening it.
- Fixing the symptom in one query instead of cleaning once, upstream.
