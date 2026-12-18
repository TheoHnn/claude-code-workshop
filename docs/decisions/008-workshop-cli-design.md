# 008 — Workshop CLI and authoring tooling design

- **Date:** 2026-12-16
- **Status:** Accepted

## Context
Participants need a one-command way to start a level, catch up and check their work, on Windows/macOS/Linux, without GitHub and often behind corporate proxies. Authors need to share step text between 3 tracks (decision 007).

## Options
1. Makefile / shell scripts — not available on Windows.
2. Python CLI with third-party deps (typer, rich) — nicer output, but participants must install the root project's deps.
3. **Stdlib-only Python CLI** run with `uv run workshop.py` — nothing to download for the CLI itself.

## Decision
- Option 3: `workshop.py` + `workshop_cli/` (stdlib only). Root `pyproject.toml` has no runtime dependency, `default-groups = []`; author deps are in groups `dev`, `build`, `mcp`.
- Each level starter ships its own `pyproject.toml`; `start` runs `uv sync` in the workspace and retries with `--system-certs` on certificate errors.
- `doctor` replaces the planned `setup/check_env.py`; its network probe goes **through uv** (Python trusted the Windows store while uv did not, so a Python probe missed the issue).
- Solutions are overlays: `solutions/<level>/step-NN/files/` applied in order by `skip --step N`, refused on uncommitted changes unless `--force`.
- Checks: `tracks/<id>/checks/<level>.py` exposes `CHECKS` built from factories in `workshop_cli/checks.py`; workshop commits (`chore(workshop):`) are excluded from commit counts.
- Steps: Jinja templates in `authoring/steps_src/`, built into `tracks/<id>/steps/` with a "generated" header; `--check` detects stale outputs.
- `hint` command dropped: hints already live in the step files.
- Ruff line length 120 (user-facing messages read better unwrapped).

## Consequences
- CLI output stays plain (no colours library).
- Workspaces have their own `.venv`; first `start` needs network.
- Generated step files are committed so participants never need Jinja.
