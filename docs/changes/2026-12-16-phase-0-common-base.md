# 2026-12-16 — Phase 0: common base

- **Type:** feat
- **Scope:** cli, authoring
- **Related:** [decision 008](../decisions/008-workshop-cli-design.md), [development plan](../../framing/development_plan.md)

## What
- `pyproject.toml` + `uv.lock` replace `requirements.txt` (groups `dev`, `build`, `mcp`; no runtime dependency).
- Participant CLI `workshop.py` + `workshop_cli/`: `doctor`, `tracks`, `start`, `status`, `check`, `skip`, `reset`.
- Checks framework (`workshop_cli/checks.py`): `file_exists`, `contains_all`, `any_file`, `conventional_commits`, `command_succeeds`, `permission_rule`, `hook_configured`.
- Authoring: `authoring/build_steps.py` (Jinja → per-track steps), `authoring/defects.py` (seeded injectors + registry with history), `authoring/STEP_FORMAT.md`.
- First real step template: Beginner Step 1 "First contact", built for the 3 tracks.
- Track metadata: `tracks/{de_one_piece,ds_pokemon,da_marvel}/track.toml`.
- Facilitator skeleton: `facilitator/{README,guide,faq}.md`.
- `.workshop_state.json` gitignored; `CLAUDE.md` updated with layout and commands.

## Why
- Phase 0 of the development plan: everything the 9 track/level combinations share.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Network probe via uv | Python `urllib` probe | urllib succeeded while uv failed on TLS on this machine |
| Auto-retry `uv sync --system-certs` | Ask participants to pass the flag | Nothing to remember during the session |
| Package name `workshop_cli` | `workshop` | Avoid clash with `workshop.py` |
| Line length 120 | Wrap messages at 100 | Readability of user-facing strings |

## Files touched
- `pyproject.toml`, `uv.lock`, `requirements.txt` (deleted), `workshop.py`, `workshop_cli/**`, `authoring/**`, `tracks/*/track.toml`, `tracks/*/steps/beginner/01-first-contact.md`, `facilitator/**`, `tests/**`, `.gitignore`, `CLAUDE.md`, `framing/development_plan.md`

## Verification
- `pytest`: 21 passed (workspace lifecycle, skip overlay + uncommitted protection, checks helpers, CLI check/reset, step builder, injectors reproducibility, registry history).
- `ruff check .`: clean.
- Real CLI on this machine: `doctor` all green with proxy warning; `tracks` lists 3 tracks; `start` reports level not available yet; auto-retry installed a probe project with system certificates.

## Follow-ups
- Owner review of the step format (Step 1 example).
- Phase 1: per-track data builders, starters, steps B2–B7, solutions, checks.
