# Improvements

Backlog of everything that could be better. Move items to a change file once done.

## Known issues
| # | Issue | Impact | Found on | Status |
|---|---|---|---|---|
| 1 | uv fails with `invalid peer certificate: UnknownIssuer` on this network; needs `--system-certs` | Participants on corporate networks may hit it during setup | 2026-12-15 | Open — document in setup README |
| 2 | `docs_guard` does not track edits made through Bash (`sed`, heredocs, scripts) | Some codebase changes may go undocumented | 2026-12-15 | Accepted limitation |
| 3 | `docs_guard` hook calls `python` from PATH; a broken venv on PATH breaks all hooks | Hooks silently fail | 2026-12-15 | Open |

| 4 | A hook pointing to a missing script blocks every Edit/Write | Lesson for the workshop: remove hook declarations before deleting their scripts | 2026-12-15 | Noted — FAQ candidate |

## Tech debt
- Dependencies still in `requirements.txt` (no `pyproject.toml` / `uv.lock`) — plan 0.1.
- `.claude/settings.local.json` is tracked by git although it is personal.

## Ideas
- Reuse `project-docs` skill + `docs_guard` hook as material for the Intermediate level (skills + hooks steps).

## Open questions
- Development plan D1–D4.
- Session dates: not scheduled yet (owner, 2026-12-15).
