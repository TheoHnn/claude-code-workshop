# CLAUDE.md — MCU Report

## Project
Self-contained HTML report for the S.H.I.E.L.D. board: MCU box office and Marvel characters.
Audience: non-technical executives → clear KPIs, few charts, every number explained.

## Commands
```bash
uv run python src/build_report.py     # → output/report.html (open it in a browser)
```

## Layout
- `data/raw/` — **read-only** CSVs; dictionary in `docs/data_dictionary.md`
- `sql/NN_name.sql` — one query per file, run by `src/build_report.py` against DuckDB views `characters` and `films`
- `templates/report.html.j2` — report layout (KPI cards + sections)
- `output/` — generated report (not committed)

## Glossary
| Term | Meaning |
|---|---|
| MCU | Marvel Cinematic Universe (films 2008–) |
| Phase | MCU release cycle (1–6) |
| Box office | Worldwide gross, USD |
| Alignment | Good / Bad / Neutral character |
| Appearances | Number of comic issues featuring the character |

## SQL conventions
- UPPERCASE keywords, snake_case aliases, explicit aliases (`SUM(box_office) AS total_box_office`).
- No `SELECT *` in report queries.
- Every KPI query has a comment explaining its business meaning.

## Working rules
- Plan before adding a section.
- Sanity-check every KPI against an independent query (counts, min/max, distinct values).
- Never modify `data/raw/`; never open `.env`.
- Document choices in `docs/`; commit with `type(scope): description`.
