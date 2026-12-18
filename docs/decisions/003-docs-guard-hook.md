# 003 — Enforce docs updates with a Stop hook + project-docs skill

- **Date:** 2026-12-15
- **Status:** Accepted

## Context
Every change to the codebase must be reflected in `docs/` (one file per change, choices made, progress). Relying on memory alone is not reliable.

## Options
1. **Instruction in CLAUDE.md only** — cheap, but Claude may forget.
2. **Hook that writes docs itself** — a shell script cannot explain *why* a change was made.
3. **PostToolUse records edits + Stop hook makes Claude document them with a skill** — deterministic trigger, Claude writes the content.

## Decision
Option 3. `docs_guard.py record` tracks Write/Edit/NotebookEdit outside `docs/`; `docs_guard.py check` blocks the stop once per batch of changes and asks for `/project-docs log`. Any file outside `docs/` counts, except local/generated artifacts.

## Consequences
- Edits made through Bash are not tracked.
- `stop_hook_active` guard prevents infinite loops.
- Per-session state in `.claude/state/` (gitignored).
