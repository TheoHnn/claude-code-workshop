# Improvements

Backlog of everything that could be better. Move items to a change file once done.

## Known issues
| # | Issue | Impact | Found on | Status |
|---|---|---|---|---|
| 1 | uv fails with `invalid peer certificate: UnknownIssuer` on this network; needs `--system-certs` | Participants on corporate networks may hit it during setup | 2026-12-15 | Mitigated — `doctor` detects it, `start` auto-retries, FAQ entry. Still to mention in participant README |
| 2 | `docs_guard` does not track edits made through Bash (`sed`, heredocs, scripts) | Some codebase changes may go undocumented | 2026-12-15 | Accepted limitation |
| 3 | `docs_guard` hook calls `python` from PATH; a broken venv on PATH breaks all hooks | Hooks silently fail | 2026-12-15 | Open |

| 4 | A hook pointing to a missing script blocks every Edit/Write | Lesson for the workshop: remove hook declarations before deleting their scripts | 2026-12-15 | Noted — FAQ candidate |

| 5 | `skip` overlays only add/overwrite files; a solution cannot delete a file | Solutions that remove files need another mechanism | 2026-12-16 | Open — add a `delete.txt` per step if needed |
| 6 | Track `[vars]` (key_file, run_command) are guesses until starters exist | Step 1 may point to a wrong file | 2026-12-16 | Fixed in Phase 1 |
| 7 | Solutions and defects registry are public in the repo | A participant can read the answers | 2026-12-16 | Accepted (good faith); could move to a private facilitator repo |
| 8 | Steps never tested with a real Claude Code session (only via `skip`) | Prompts may behave differently, timing unknown | 2026-12-16 | Open — owner test session |
| 9 | Windows console mangles non-ASCII in participant scripts' output | Cosmetic | 2026-12-16 | Mitigated — ASCII in printed messages |
| 10 | Repo stored in a Proton Drive folder: sync "name clash" renamed `.git` internals and 6 files | All files shown untracked, CLAUDE.md not loaded | 2026-12-18 | Fixed — repo moved to `C:\Users\griff\Documents\DEV`; FAQ candidate for participants (never clone into OneDrive / Proton / Dropbox) |

## Tech debt
- `.claude/settings.local.json` is tracked by git although it is personal.

## Ideas
- Reuse `project-docs` skill + `docs_guard` hook as material for the Intermediate level (skills + hooks steps).

## Open questions
- Session dates: not scheduled yet (owner, 2026-12-15).
