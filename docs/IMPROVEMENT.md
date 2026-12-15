# Improvements

Backlog of everything that could be better. Move items to a change file once done.

## Known issues
| # | Issue | Impact | Found on | Status |
|---|---|---|---|---|
| 1 | uv fails with `invalid peer certificate: UnknownIssuer` on this network; needs `--system-certs` | Participants on corporate networks may hit it during setup | 2026-12-15 | Open — document in setup README |
| 2 | `docs_guard` does not track edits made through Bash (`sed`, heredocs, scripts) | Some codebase changes may go undocumented | 2026-12-15 | Accepted limitation |
| 3 | `docs_guard` hook calls `python` from PATH; a broken venv on PATH breaks all hooks | Hooks silently fail | 2026-12-15 | Open |

## Tech debt
- Legacy first-version content still in the repo: `.claude/commands/` (bounty-report, data-quality, sql-review), `.claude/hooks/pre-tool-use.py`, `dbt_project/`, `src/`, `steps/`, root `CLAUDE.md` / `README.md`.
- Dependencies still in `requirements.txt` (no `pyproject.toml` / `uv.lock`).

## Ideas
- Reuse `project-docs` skill + `docs_guard` hook as material for the Intermediate level (skills + hooks steps).

## Open questions
- TODO: dates of the test session and live session?
