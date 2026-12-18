# FAQ — known blockers

## `uv` fails with `invalid peer certificate: UnknownIssuer`
A corporate proxy intercepts TLS. Add `--system-certs`:
`uv run workshop.py start --track de --level beginner --system-certs` (and `uv sync --system-certs`).

## Every Edit/Write fails with "PreToolUse hook error ... No such file or directory"
A hook declared in `.claude/settings.json` points to a script that no longer exists, and Claude Code blocks every matching tool call.
Fix: remove the hook entry from `settings.json` (by hand, or ask Claude to do it with a shell command), or restore the script.

## Hooks silently fail / `python` not found
The `python` on PATH may be a broken virtual environment. Check with `python --version` in the same terminal; deactivate or recreate the venv.

## Every file suddenly shows as untracked / files renamed "(# Name clash …)" / "conflicted copy"
The repo lives in a cloud-synced folder (OneDrive, Dropbox, Proton Drive, iCloud). The sync tool renamed files inside `.git/` (branch ref, index) and in the project.
Fix: rename the files back (remove the suffix), restore `.git/refs/heads/<branch>`, run `git reset` (rebuilds the index, keeps your files), `git fsck`. Then move the repo to a local, non-synced folder. Participant workspaces (`~/claude-workshop/`) must not be synced either.

## `workshop.py skip` refuses to run
The workspace has uncommitted changes. Commit them (`git add -A && git commit -m "wip"`) or use `--force` to overwrite.
