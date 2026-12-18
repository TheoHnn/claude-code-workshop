# 2026-12-15 — Documentation harness: project-docs skill + docs_guard hook

- **Type:** feat
- **Scope:** harness
- **Related:** [decision 003](../decisions/003-docs-guard-hook.md)

## What
- `.claude/skills/project-docs/SKILL.md` + `templates/` — modes `init`, `log <summary>`, `decision <title>`.
- `.claude/hooks/docs_guard.py` — `record` (PostToolUse on Write|Edit|NotebookEdit) and `check` (Stop).
- Hooks wired in `.claude/settings.json`; `.claude/state/` added to `.gitignore`.
- `docs/` initialised with this skill.

## Why
- Owner requirement: `docs/` must be updated after every change to the codebase.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Any file outside `docs/` triggers the reminder (incl. `.md`) | Ignore Markdown files | Owner wants every codebase change documented |
| No "trivial change" escape in the reminder | Let Claude skip trivial edits | Owner request: the hook must only lead to docs updates |
| Reminder fires once per batch of changes | Block until docs updated | Avoid infinite loops / blocking the session |

## Files touched
- `.claude/skills/project-docs/**`, `.claude/hooks/docs_guard.py`, `.claude/settings.json`, `.gitignore`, `docs/**`

## Verification
- Manual tests with simulated payloads: code edit → block once; second check → silent; docs edit after code → silent; `stop_hook_active` → silent; `.venv/` edit ignored.
- Hook fired for real in this session and triggered this documentation.

## Follow-ups
- Bash edits not tracked (IMPROVEMENT.md #2).
