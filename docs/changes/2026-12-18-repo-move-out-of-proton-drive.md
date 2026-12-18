# 2026-12-18 — Repair Proton Drive sync damage and move the repo

- **Type:** chore
- **Scope:** repo

## What
- On 2026-12-17, Proton Drive sync flagged "name clashes" and renamed files with a `(# Name clash 2026-12-17 …)` suffix:
  `.git/refs/heads/rebuild/workshop-v2`, `.git/index`, `CLAUDE.md`, `README.md`, `docs/CHANGELOG.md`, `framing/development_plan.md`, `tests/test_authoring.py`, `tests/test_checks.py` (+ ruff cache).
- Symptom: git saw an empty branch, every file untracked; Claude Code no longer loaded `CLAUDE.md`.
- Repair in the old location: files renamed back (all identical to commit `4513c1d`), branch ref restored, index rebuilt (`git reset`), ruff cache deleted. `git fsck` clean.
- Repo cloned from the repaired copy into `C:\Users\griff\Documents\DEV\claude-code-workshop`, `origin` set to GitHub, `.venv` recreated with `uv sync --all-groups --system-certs`.

## Why
- Sync services (Proton Drive, OneDrive, Dropbox) conflict with git's many small, frequently rewritten files in `.git/` and with `.venv/` / caches: risk of renamed or corrupted repository data. GitHub is the backup.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Clone from the repaired local repo | Clone from GitHub | Keeps exactly the same branches and tags, no network auth needed |
| Keep the old folder until the owner checks the new one | Delete it immediately | Deletion in a synced folder is not reversible from here |

## Verification
- New location: `pytest` 26 passed, `ruff` clean, steps/solutions fresh, `git status` clean, branch `rebuild/workshop-v2` at `4513c1d` = `origin/rebuild/workshop-v2`.

## Follow-ups
- Owner deletes the old Proton Drive copy once satisfied.
- Add a participant FAQ entry: never clone the workshop into a cloud-synced folder.
