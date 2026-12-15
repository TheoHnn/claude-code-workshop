# 2026-12-15 — Workshop framing document

- **Type:** docs
- **Scope:** framing
- **Related:** [decision 001](../decisions/001-workshop-framing.md)

## What
- Created [framing/workshop_plan.md](../../framing/workshop_plan.md): decisions summary, 3 tracks, hidden defects, common intro, per-level plan (steps, Claude Code concepts, tasks per track, Definition of Done), target repo structure, step format, decisions Q1–Q9.
- Parallelism moved to the last Advanced step (A6), as the owner asked.
- Auto memory + user CLAUDE.md moved to Beginner step B3.

## Why
- Frame the whole project with the owner before writing any code.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Framing doc in French | English | Working document with a French-speaking owner; workshop content stays English |
| Local MCP ticket server (official SDK) | Jira / Linear / GitHub Issues | Standalone, no accounts, same for everyone, still shows how a real MCP works |
| Python CLI `workshop.py` | Makefile | `make` is not available on Windows |

## Files touched
- `framing/workshop_plan.md`

## Verification
- Reviewed with the owner over several rounds; answers integrated.

## Follow-ups
- Session dates (added to IMPROVEMENT.md).
