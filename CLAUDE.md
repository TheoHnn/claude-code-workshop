# CLAUDE.md — Claude Code Workshop (v2 rebuild)

## What this repo is
Source repo of a hands-on **Claude Code workshop** for data profiles (Data Engineer, Data Scientist, Data Analyst) who have barely used Claude Code. ~15 participants, one 1h15 in-person session, content reusable afterwards.

- Framing (source of truth for scope, French): `framing/workshop_plan.md`
- Project tracking: `docs/` (progress, decisions, one file per change)
- First version archived at git tag `legacy-v1`

## Target design (summary)
- 3 tracks: **DE** One Piece (dbt + DuckDB) · **DS** Pokémon (scikit-learn + Streamlit, `.py` only) · **DA** Marvel (DuckDB SQL + HTML report)
- 3 independent levels per track: Beginner / Intermediate / Advanced, each with its own starter, steps, hints, solutions, checks and Definition of Done
- Fully standalone and local (no GitHub account), Python 3.12 + uv, Windows/macOS/Linux
- Real data where available + hidden defects injected by script, tracked in a defects registry
- Build order: **by level** (common base → Beginner ×3 tracks → Intermediate ×3 → Advanced ×3)

## Working rules
- **Ask before any significant initiative.** The workshop owner decides scope; propose options with a recommendation.
- Plan before any non-trivial change.
- After every change to the codebase, update `docs/` with the `project-docs` skill (enforced by the `docs_guard` hook).
- Commit after each coherent step, on the `rebuild/workshop-v2` branch.

## Conventions
- All workshop content in **English** (steps, code, docs, slides).
- Python: snake_case, Google-style docstrings on public functions, type hints, explicit names (`df_characters`, not `df2`).
- SQL: UPPERCASE keywords, snake_case names, explicit aliases, no `SELECT *` in marts/gold models.
- Git: `type(scope): description`, types `feat`, `fix`, `refactor`, `docs`, `test`, `chore`.
- Cross-platform: no `make`, no bash-only scripts for participants — use Python (`workshop.py`).

## Commands
```bash
uv venv --python 3.12 .venv           # create env
uv pip install -r requirements.txt    # install deps (add --system-certs behind TLS-intercepting proxies)
```
