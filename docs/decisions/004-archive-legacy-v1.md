# 004 — Archive the first workshop version, then delete it

- **Date:** 2026-12-15
- **Status:** Accepted

## Context
The repo contained a first workshop version (One Piece only, dbt, steps) that does not match the v2 framing.

## Options
1. **Tag then delete** — clean tree, history kept.
2. **Reuse One Piece data** — keeps CSVs but mixes old and new designs.
3. **Delete without tag** — history only.
4. **Move to `legacy/`** — clutters the repo and Claude's context.

## Decision
Option 1: tag `legacy-v1` (commit `53d35bd`), then delete. Old CSVs remain retrievable with `git show legacy-v1:data/raw/<file>`.

## Consequences
- The DE One Piece dataset will be rebuilt by the data pipeline (plan 0.6).
