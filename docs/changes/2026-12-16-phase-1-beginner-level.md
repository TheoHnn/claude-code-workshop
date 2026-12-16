# 2026-12-16 — Phase 1: Beginner level for the 3 tracks

- **Type:** feat
- **Scope:** tracks, data, authoring, cli
- **Related:** [decision 009](../decisions/009-beginner-level-design.md)

## What
- Data builders + 14-defect registry (`authoring/data/`, `facilitator/defects_registry.*`).
- Beginner starters for DE (dbt bronze), DS (loaders + TODO train), DA (DuckDB + Jinja report skeleton), each with `pyproject.toml`, `uv.lock`, `.python-version`, `_gitignore`, `_env` (fake secrets).
- Steps B2–B7 (shared templates) + SOLUTION.md for B1–B7 (shared templates) → 21 steps + 21 solutions built.
- Solution overlays per track: data dictionary (2), CLAUDE.md + README (3), naive deliverable (5), fixes + IMPROVEMENT (6), METHOD + decision record (7).
- Beginner checks per track (12–13 checks).
- CLI: template dotfile renaming; checks `contains_at_least`, `not_committed`, `command_succeeds(cwd=...)`; VIRTUAL_ENV stripped for check commands.
- Builder renders `authoring/solutions_src/` → `tracks/*/solutions/<level>/step-NN/SOLUTION.md`.
- Participant README at repo root.

## Why
- Owner request: Beginner level of every track playable end to end, for a test session as a participant.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Ship `uv.lock` in starters | Generate at `start` | Workspace stays clean (skip requires it) + pinned versions |
| `_gitignore` / `_env` template names | Root `.gitignore` negations | Nested `.gitignore` wins over root negations |
| Bronze as tables (DE) | Views | DuckDB cast pushdown broke `TRY_CAST` on views |
| `output/` and `reports/figures/` gitignored in starters | Commit generated files | 4.7 MB HTML report per commit |
| Neutralised hints in early solutions | Keep "helpful" open questions | `skip` writes them into the workspace, Claude would read them before Step 6 |

## Verification
- `pytest`: 26 passed; `ruff`: clean; step/solution outputs fresh (`--check`).
- Real end-to-end per track (start with install, skip 2/3/5/6/7, run deliverable, 3 commits, `check`): DE 12/12, DS 13/13, DA 13/13.
- Negative: fresh DS workspace 2/13; DS at Step 5 fails the plausibility check (0.987).
- Step 5 → 6 numbers measured: DE 536 NULL bounties → 0, 3045 → 3000 pirates, 17 → 6 regions; DS 0.987 → 0.767 (dummy 0.513); DA $26.4B/37 films → $31.6B/35 films.

## Follow-ups
- Owner test session as a participant (with Claude Code for real, not via `skip`).
- Facilitator guide: when to reveal defects, timing per step.
