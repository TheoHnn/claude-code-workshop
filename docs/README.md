# Documentation

Project tracking documentation for the **Claude Code workshop** rebuild. Keep it up to date after every change to the codebase (`/project-docs log`). The `docs_guard` hook ([.claude/hooks/docs_guard.py](../.claude/hooks/docs_guard.py)) reminds Claude to do it.

| File | Purpose |
|---|---|
| [METHOD.md](METHOD.md) | How we work: workflow, conventions, tools |
| [PROGRESS.md](PROGRESS.md) | Logbook: status, milestones, next steps |
| [IMPROVEMENT.md](IMPROVEMENT.md) | Known issues, tech debt, ideas, open questions |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Components, data flow, folder layout |
| [GLOSSARY.md](GLOSSARY.md) | Business and technical terms |
| [CHANGELOG.md](CHANGELOG.md) | One line per change, newest first |
| [decisions/](decisions/) | Architecture Decision Records |
| [changes/](changes/) | One file per meaningful modification |

Workshop framing (French working documents): [../framing/workshop_plan.md](../framing/workshop_plan.md) · [../framing/development_plan.md](../framing/development_plan.md)

## Decision index

| # | Title | Status |
|---|---|---|
| [001](decisions/001-workshop-framing.md) | Workshop framing: 3 tracks × 3 independent levels, English, standalone | Accepted |
| [002](decisions/002-python-312-and-uv.md) | Python 3.12 managed with uv | Accepted |
| [003](decisions/003-docs-guard-hook.md) | Enforce docs updates with a Stop hook + project-docs skill | Accepted |
| [004](decisions/004-archive-legacy-v1.md) | Archive the first workshop version (`legacy-v1`), then delete it | Accepted |
| [005](decisions/005-build-order-by-level.md) | Build the workshop level by level | Accepted |
| [006](decisions/006-pokemon-data-pokeapi.md) | Pokémon data: PokéAPI stats + simulated battles | Accepted |
| [007](decisions/007-development-plan-choices.md) | Development plan choices: workspace, shared steps, slides, data volume | Accepted |
| [008](decisions/008-workshop-cli-design.md) | Workshop CLI and authoring tooling design | Accepted |
| [009](decisions/009-beginner-level-design.md) | Beginner level design: data, starters, solutions, checks | Accepted |
| [010](decisions/010-participant-setup-guide.md) | Participant setup guide: illustrated SETUP.md with generated SVG terminal images | Accepted |
