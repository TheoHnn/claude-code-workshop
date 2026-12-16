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
| Participant CLI | `workshop.py`, `workshop_cli/` | doctor / tracks / start / status / check / skip / reset (stdlib only) |
| Checks framework | `workshop_cli/checks.py` | Definition of Done check factories, loaded from `tracks/<id>/checks/<level>.py` |
| Step builder | `authoring/build_steps.py` | Jinja templates `authoring/steps_src/` → `tracks/<id>/steps/` |
| Defects toolkit | `authoring/defects.py` | Seeded defect injectors + registry with history → `facilitator/defects_registry.*` |
| Data builders | `authoring/data/build_{de,ds,da}.py`, `build_all.py` | Download / generate raw data, inject defects → `tracks/*/starters/<level>/data/raw/` |
| Solution templates | `authoring/solutions_src/<level>/step-NN.md` | → `tracks/*/solutions/<level>/step-NN/SOLUTION.md` |
| Tracks | `tracks/<id>/track.toml` | Track metadata + template variables |
| Facilitator kit | `facilitator/` | Run sheet, FAQ, defects registry |

## Data flow
```
Claude edits a file ──PostToolUse──> docs_guard.py record ──> .claude/state/docs_guard_<session>.json
Claude stops        ──Stop────────> docs_guard.py check  ──> block once → /project-docs log → docs/
```

## Participant flow
```
uv run workshop.py doctor
uv run workshop.py start --track de --level beginner
   └─ copies tracks/de_one_piece/starters/beginner → ~/claude-workshop/de_one_piece-beginner/
      git init + "chore(workshop): start" commit, uv sync (auto --system-certs retry)
cd ~/claude-workshop/de_one_piece-beginner && claude      # steps read from the repo
uv run workshop.py skip --step 3     # overlay solutions step-01..03/files, commit
uv run workshop.py check             # run tracks/de_one_piece/checks/beginner.py
```

## Folder layout
```
claude-code-workshop/
├── workshop.py, workshop_cli/   # participant CLI
├── authoring/                   # step templates + builder, defects toolkit, STEP_FORMAT.md
├── facilitator/                 # run sheet, FAQ, defects registry (+ slides in Phase 4)
├── mcp/ticket_tracker/          # local MCP ticket server (Phase 3)
├── tests/
└── tracks/{de_one_piece,ds_pokemon,da_marvel}/
    ├── track.toml
    ├── steps/<level>/           # generated
    ├── starters/<level>/        # own pyproject.toml per starter
    ├── solutions/<level>/step-NN/{SOLUTION.md,files/}
    └── checks/<level>.py
```

## External dependencies
| Dependency | Version | Why |
|---|---|---|
| Python | 3.12 | Runtime (`.python-version`) |
| uv | 0.13.x | Environment + dependency management |
| pytest, ruff | group `dev` | Tests, lint |
| jinja2, pandas, requests, python-pptx | group `build` | Step builder, data builders, slides |
| mcp | group `mcp` | Local MCP ticket server (Phase 3) |
