# Improvements

## Data quality issues found (Step 6 verification)
| # | Issue | How we found it | Impact before fix | Fix |
|---|---|---|---|---|
| 1 | 7 films have box office in **millions** of USD (`2799.4`) | `ORDER BY box_office_worldwide` — tiny values; ratio to budget < 0.01 | Total box office **$26.4B instead of $31.6B** | `films_clean`: values < 100,000 × 1,000,000 |
| 2 | 2 films listed twice with a variant title | `COUNT(*)` = 37 vs 35 MCU films; same `release_date` twice | Film count and totals inflated | `films_clean`: one row per release date |
| 3 | Exact duplicate character rows | `COUNT(*)` vs `COUNT(DISTINCT page_id)` | 164 characters counted twice | `characters_clean`: `DISTINCT` |
| 4 | `ALIVE` spelled 7 ways (`Living Characters`, `Alive`, `alive`, `Dead`...) | `GROUP BY ALIVE` | "Characters alive" KPI wrong (73% vs 77%) | Normalised to `Alive` / `Deceased` |
| 5 | `Year` is a float with NULLs; `APPEARANCES` has NULLs | Schema inference (DOUBLE) | Averages silently ignore NULLs | Cast to INTEGER, NULLs kept and labelled |

## Ideas
- Box office per budget dollar (ROI) by phase.
- Characters introduced per decade, by alignment.
- Ask the source to deliver box office in a single unit.
