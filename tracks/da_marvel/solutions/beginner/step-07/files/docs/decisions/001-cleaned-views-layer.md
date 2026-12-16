# 001 — A cleaned-views layer between raw data and report queries

- **Status:** Accepted

## Context
Report queries read the raw CSVs directly. Unit errors, duplicates and spelling variants (see `docs/IMPROVEMENT.md`) produced wrong KPIs that *looked* plausible ($26.4B instead of $31.6B).

## Options
1. Fix each report query individually — duplicated logic, easy to forget one.
2. **Cleaned views (`sql/views/`) created at connection time; report queries read only `*_clean` views.**
3. Clean the CSV files — forbidden (raw data is read-only).

## Decision
Option 2: `films_clean` and `characters_clean`, loaded in file order by `connect()`.

## Consequences
- Cleaning rules live in one place and are commented.
- New queries must use `*_clean` views (rule to add to CLAUDE.md).
