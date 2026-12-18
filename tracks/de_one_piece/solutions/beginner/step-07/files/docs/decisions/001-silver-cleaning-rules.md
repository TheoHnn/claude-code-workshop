# 001 — Cleaning rules of the silver layer

- **Status:** Accepted

## Context
The raw extract contains mixed bounty formats, duplicated pirates, misspelled regions, unknown crews and future-dated updates (see `docs/IMPROVEMENT.md`). The dashboard needs one trustworthy row per pirate and per bounty update.

## Options
1. **Reject bad rows** — simple, but loses pirates and bounties.
2. **Fix what is unambiguous, flag the rest** — keeps data, keeps traceability.
3. **Fix upstream only** — right long-term, but blocks the dashboard today.

## Decision
Option 2 in `silver`:
- parse the 3 bounty formats; keep `raw_bounty` for audit;
- deduplicate pirates on `character_id`;
- normalise regions with the `normalize_sea_region` macro;
- unknown crews → `crew_id` NULL, raw value kept in `raw_crew_id`;
- exclude updates dated after the `extract_date` var.

And ask the provider to fix formats at the source (option 3) in parallel.

## Consequences
- Every rule is tested in `_silver.yml` (`unique`, `relationships`, `accepted_values`).
- Bounties from `M`/`B` values are approximations (±5M).
