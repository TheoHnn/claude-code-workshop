# CLAUDE.md — Marine Intelligence Pipeline

## Project
dbt + DuckDB pipeline feeding the Marine HQ dashboard: pirate crews, bounties, threat levels.
Layers: `bronze` (raw CSV as text) → `silver` (typed, cleaned, tested) → `gold` (business marts, later).

## Commands
```bash
cd dbt_project && uv run dbt build          # run models + tests
cd dbt_project && uv run dbt build -s silver  # one layer
cd dbt_project && uv run dbt show -s silver_characters --limit 10
```
Always run dbt from `dbt_project/` (CSV paths are relative to it). The database is `dbt_project/marine.duckdb`.

## Data
- Raw files: `data/raw/*.csv` — **never modify them**. Dictionary: `docs/data_dictionary.md`.
- Relations: crews ──< characters ──< bounty_history.

## Glossary
| Term | Meaning |
|---|---|
| Bounty | Reward in Berries issued on a pirate — proxy for danger |
| Crew | Pirate crew (`crew_id`) |
| Sea region | East Blue, West Blue, North Blue, South Blue, Grand Line, New World |
| Threat level | Low → Medium → High → Critical (crew level) |
| Devil fruit | Special power; types Paramecia, Zoan, Logia |
| Haki | Combat ability: observation, armament, conqueror |

## SQL conventions
- UPPERCASE keywords, snake_case names, explicit aliases (`SUM(bounty) AS total_bounty`).
- One model per file, named `<layer>_<entity>.sql`; `SELECT *` only in bronze.
- Every silver model has tests in `_silver.yml` (at least `unique` + `not_null` on the key).

## Working rules
- Plan before changing more than one model.
- After a change: `dbt build`, then check row counts and NULLs — green tests are not enough.
- Document choices in `docs/` and commit with `type(scope): description`.
- Never read or print `.env`.
