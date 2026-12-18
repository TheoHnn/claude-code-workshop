# Improvements

## Data quality issues found (Step 6 verification)
| # | Issue | How we found it | Impact before fix | Fix in silver |
|---|---|---|---|---|
| 1 | `bounty_history.bounty` in 3 formats (`1500000`, `1,500,000`, `1.5B` / `300.0M`) | Counted NULLs after `TRY_CAST` | **536 bounties silently NULL** | Parse the 3 formats |
| 2 | Duplicated `character_id` (name uppercased or padded) | `COUNT(*)` 3045 vs `COUNT(DISTINCT character_id)` 3000 | Pirates counted twice | Keep the cleanest spelling |
| 3 | `sea_region` spelled 17 ways (`Grand line`, `New Wolrd`...) | `GROUP BY sea_region` | Regional totals split | Normalise to the 6 regions (macro) |
| 4 | `crew_id` pointing to unknown crews (C999, C404, C000) | `relationships` test / LEFT JOIN | Pirates attached to ghost crews | NULL + `raw_crew_id` kept |
| 5 | Bounty updates dated in the future (2027–2030) | `MAX(effective_date)` | Wrong "latest bounty" | Excluded after `extract_date` var |

## Known limitations
- `1.5B` / `300.0M` values were rounded at the source: up to ±5M Berries of precision lost.
- `current_bounty` (characters) is not reconciled with the latest `bounty_history` value yet.

## Ideas
- Add a `gold` layer: bounty per crew, threat index per region.
- Ask the data provider to export bounties as integers only.
