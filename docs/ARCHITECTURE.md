# Architecture

## Overview
Hands-on Claude Code workshop for data profiles (Data Engineer, Data Scientist, Data Analyst) who have barely used it. Three pop-culture tracks (One Piece DE, Pokémon DS, Marvel DA), each with three independent levels (Beginner / Intermediate / Advanced). Fully standalone and local. The target design is in [../framing/workshop_plan.md](../framing/workshop_plan.md) and [../framing/development_plan.md](../framing/development_plan.md). The first version is archived at tag `legacy-v1`.

## Components
| Component | Path | Responsibility |
|---|---|---|
| Framing document | `framing/workshop_plan.md` | Validated decisions and per-level plan |
| Development plan | `framing/development_plan.md` | Build phases 0–5 |
| Project docs | `docs/` | Project tracking (this folder) |
| Docs skill | `.claude/skills/project-docs/` | Creates / updates `docs/` from templates |
| Docs guard hook | `.claude/hooks/docs_guard.py` | Records codebase edits, makes Claude update `docs/` before stopping |

## Data flow
```
Claude edits a file ──PostToolUse──> docs_guard.py record ──> .claude/state/docs_guard_<session>.json
Claude stops        ──Stop────────> docs_guard.py check  ──> block once → /project-docs log → docs/
```

## Folder layout (target, from the framing)
```
claude-code-workshop/
├── workshop.py           # CLI: start / skip / check / reset
├── setup/                # Environment checks
├── slides/               # PowerPoint + cheat sheet
├── facilitator/          # Facilitator guide, defects registry, FAQ
├── mcp/ticket_tracker/   # Local MCP ticket server
└── tracks/{de_one_piece,ds_pokemon,da_marvel}/
    ├── steps/  starters/  solutions/  checks/
```

## External dependencies
| Dependency | Version | Why |
|---|---|---|
| Python | 3.12 | Runtime (`.python-version`) |
| uv | 0.13.x | Environment + dependency management |
| Project libs | see `requirements.txt` | pandas, dbt-duckdb, duckdb, streamlit, plotly, pytest… |
