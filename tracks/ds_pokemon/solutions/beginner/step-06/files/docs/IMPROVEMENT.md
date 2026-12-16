# Improvements

## Issues found (Step 6 verification)
| # | Issue | How we found it | Impact | Fix |
|---|---|---|---|---|
| 1 | **Data leakage**: `p1_hp_remaining` > 0 exactly when the first Pokémon wins | Accuracy 98.7% was too good; `(p1_hp_remaining > 0) == first_wins` is always true | Model useless before a battle | Column dropped (`POST_BATTLE_COLUMNS`) |
| 2 | 150 battles of a Pokémon against itself, always "won" by the first | `(first_pokemon == second_pokemon).sum()` | Noise, biased toward "first wins" | Rows removed |
| 3 | Missing `type_2` encoded as empty, `None` and `none` | `value_counts(dropna=False)` | "None" would become a fake type | Not used yet — normalise before using types |
| 4 | Alternate forms (Mega, regional...) share the same `name` | `name.duplicated()` | A join on `name` multiplies rows | Always join on `pokemon_id` |

## Results
| Version | Accuracy | Notes |
|---|---|---|
| Step 5 (with leakage, single split) | 0.987 | Invalid |
| Step 6 (stat differences, 5-fold CV) | 0.767 ± 0.001, ROC AUC 0.853 | Dummy: 0.513 |

## Ideas
- Type advantage features from `type_chart.csv` (needs issue 3 fixed first).
- Try gradient boosting; calibrate probabilities for the app.
