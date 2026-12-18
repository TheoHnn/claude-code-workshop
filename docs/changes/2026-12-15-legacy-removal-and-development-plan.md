# 2026-12-15 — Legacy removal and development plan

- **Type:** refactor
- **Scope:** repo
- **Related:** [004](../decisions/004-archive-legacy-v1.md), [005](../decisions/005-build-order-by-level.md), [006](../decisions/006-pokemon-data-pokeapi.md)

## What
- Created branch `rebuild/workshop-v2`.
- Committed the uncommitted first-version work (medallion dbt models, new CSVs) and tagged it `legacy-v1`.
- Removed legacy content: `.claude/commands/`, `.claude/hooks/pre-tool-use.py`, `.devcontainer/`, `data/`, `dbt_project/`, `src/`, `steps/`, `one_piece.duckdb`.
- Removed the legacy `PreToolUse` hook from `.claude/settings.json`.
- Rewrote root `CLAUDE.md` (authoring context for the v2 rebuild) and `README.md` (WIP landing page).
- Added [framing/development_plan.md](../../framing/development_plan.md): phases 0–5, built by level, open questions D1–D4.

## Why
- Owner decisions: archive then delete legacy, build by level, PokéAPI + simulated battles, commit on a branch.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Snapshot uncommitted legacy work before tagging | Tag the last commit only | Unsaved medallion models and CSVs would have been lost |
| Keep `requirements.txt` for now | Delete with legacy | `.venv` still relies on it until `pyproject.toml` (plan 0.1) |
| Remove `PreToolUse` via a Python one-liner | Edit tool | The hook pointed to a deleted script and blocked every Edit/Write |

## Files touched
- Legacy folders (deleted), `.claude/settings.json`, `CLAUDE.md`, `README.md`, `framing/development_plan.md`

## Verification
- `git tag` → `legacy-v1` on `53d35bd`; `git ls-files` contains no legacy folders.
- `settings.json` valid JSON with only `PostToolUse` + `Stop` hooks.

## Follow-ups
- Answer D1–D4 in the development plan, then start Phase 0.
