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

## Repo layout
- `workshop.py` + `workshop_cli/` — participant CLI, **stdlib only** (doctor, tracks, start, status, check, skip, reset)
- `authoring/` — author tooling: `build_steps.py` (Jinja step templates → `tracks/*/steps/`), `defects.py` (defect injectors + registry), `STEP_FORMAT.md`, `steps_src/`
- `tracks/<id>/` — `track.toml`, `steps/` (generated, never edit), `starters/<level>/`, `solutions/<level>/step-NN/{SOLUTION.md,files/}`, `checks/<level>.py`
- `facilitator/` — run sheet, FAQ, defects registry (facilitators only)
- Track dependencies live in each starter's own `pyproject.toml` + `uv.lock` (run `uv lock --system-certs` in the starter after changing deps).
- Starter dotfiles are stored as `_gitignore` / `_env` (renamed by `start`).
- Never let early-step solutions hint at the hidden defects (they are discovered in Step 6).

## Commands
```bash
uv sync --all-groups --system-certs        # author env (--system-certs: TLS-intercepting proxy on this machine)
uv run --no-sync pytest -q                 # tests
uv run --no-sync ruff check .              # lint
uv run --no-sync python -m authoring.data.build_all       # rebuild raw data of every track + defects registry
uv run --no-sync python -m authoring.build_steps          # rebuild steps + SOLUTION.md from templates
uv run --no-sync python -m authoring.build_steps --check  # fail if step files are stale
uv run --no-sync python -m authoring.build_setup_images   # rebuild SETUP.md terminal images (assets/setup/)
uv run workshop.py doctor | tracks | start --track de --level beginner | status | check | skip --step N | reset
```
Set `CLAUDE_WORKSHOP_HOME` to a temp folder when testing `start` locally.
