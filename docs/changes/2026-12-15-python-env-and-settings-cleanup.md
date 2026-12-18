# 2026-12-15 — Python 3.12 + uv, settings cleanup

- **Type:** refactor
- **Scope:** env
- **Related:** [decision 002](../decisions/002-python-312-and-uv.md)

## What
- Deleted the untracked, broken `venv/` (pointed to a deleted `C:\Python314`).
- Installed uv 0.13.15 with the system Python 3.12.
- Pinned Python 3.12 in `.python-version`; created `.venv/` with uv and installed `requirements.txt`.
- `.claude/settings.json`: removed unrecognised keys `customCommands` and `permissions.paths`; hook commands now use `$CLAUDE_PROJECT_DIR` (path contains spaces).

## Why
- The broken venv shadowed `python` on PATH and made every hook fail.
- Owner decision: Python 3.12 + uv.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Keep `requirements.txt` for now | Migrate to `pyproject.toml` now | Structure will be rebuilt with the development plan |
| Install uv via `pip --user` | Official PowerShell installer | Avoid piping a remote script into a shell |

## Files touched
- `venv/` (deleted), `.python-version`, `.venv/` (local), `.claude/settings.json`

## Verification
- `python --version` → 3.12.10; `.venv/Scripts/python --version` → 3.12.10.
- `settings.json` parses as valid JSON; hooks run with plain `python`.
- Dependency install needed `--system-certs` (TLS interception on this network).

## Follow-ups
- Document `--system-certs` in setup README (IMPROVEMENT.md #1).
- Migrate to `pyproject.toml` + `uv.lock`.
