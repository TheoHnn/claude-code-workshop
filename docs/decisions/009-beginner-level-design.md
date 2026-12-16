# 009 — Beginner level design: data, starters, solutions, checks

- **Date:** 2026-12-16
- **Status:** Accepted

## Context
Phase 1 must make the Beginner level playable end to end on the 3 tracks, with hidden defects that participants discover themselves (Step 6) and solutions that never spoil them earlier.

## Decision
- **Data builders** (`authoring/data/build_*.py`, `build_all.py`): seeded, deterministic, ~10 s. DE fully synthetic (procedural names, no canon characters); DS = PokéAPI CSV dumps + simulated battles with a leakage column; DA = FiveThirtyEight characters + hand-compiled approximate MCU box office. Downloads cached in `authoring/.cache/` (gitignored) via urllib (OS certificate store).
- **Defects registry** generated in `facilitator/defects_registry.{json,md}` (14 defects, incl. 3 "natural" ones).
- **Starters** ship their own `pyproject.toml` + `uv.lock` (pinned, and `uv sync` leaves the workspace clean) and `.python-version` 3.12. Dotfiles are stored as `_gitignore` / `_env` and renamed by `start` / `skip` (a real `.gitignore` in the starter would hide its `.env` from the workshop repo).
- **Fake secrets** in each starter `.env` (security discussion in Step 7; enforcement at Intermediate).
- **Step 5 solutions are deliberately naive but green** (DE: `TRY_CAST` silently nulls 536 bounties; DS: leakage → 0.987; DA: $26.4B instead of $31.6B). Step 6 solutions fix and document.
- Early solutions (steps 2–3) must not hint at defects — reviewed and neutralised.
- **DE bronze materialised as tables**: as views, DuckDB pushed casts into the CSV reader and `TRY_CAST` failed.
- **SOLUTION.md generated** from `authoring/solutions_src/` (same Jinja mechanism as steps); code overlays (`files/`) are hand-written per track.
- **Checks** are tolerant (N keywords out of a list) and include a plausibility check (DS accuracy 0.60–0.95) and `.env` not committed.
- Participant project code (`tracks/*/starters`, `tracks/*/solutions`) is excluded from the root ruff config.

## Consequences
- Public repo contains solutions and the defects registry: motivated participants can read them (accepted — the workshop relies on good faith).
- Rebuilding data changes the numbers quoted in solutions/docs only if seeds or sources change.
- DA box office figures are approximate and labelled as such.
