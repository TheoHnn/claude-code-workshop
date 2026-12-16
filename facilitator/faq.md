# FAQ — known blockers

## `uv` fails with `invalid peer certificate: UnknownIssuer`
A corporate proxy intercepts TLS. Add `--system-certs`:
`uv run workshop.py start --track de --level beginner --system-certs` (and `uv sync --system-certs`).

## Every Edit/Write fails with "PreToolUse hook error ... No such file or directory"
A hook declared in `.claude/settings.json` points to a script that no longer exists, and Claude Code blocks every matching tool call.
Fix: remove the hook entry from `settings.json` (by hand, or ask Claude to do it with a shell command), or restore the script.

## Hooks silently fail / `python` not found
The `python` on PATH may be a broken virtual environment. Check with `python --version` in the same terminal; deactivate or recreate the venv.

## `workshop.py skip` refuses to run
The workspace has uncommitted changes. Commit them (`git add -A && git commit -m "wip"`) or use `--force` to overwrite.
