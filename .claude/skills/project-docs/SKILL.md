---
name: project-docs
description: Create or update the project tracking documentation in docs/ (method, progress log, improvements, changelog, architecture, glossary, decision records, one file per change). Use when the user asks to set up or update documentation, log a change, record a decision, or when the docs reminder hook says code changed without docs being updated.
argument-hint: "[init | log <summary> | decision <title>]"
---

# Project documentation

You maintain the `docs/` folder that tracks this project: what was done, why, how, and what is left.
Templates live next to this file in `templates/`. Read them before creating any file.

## Target structure

```
docs/
├── README.md          # Index of the docs folder + how to maintain it
├── METHOD.md          # How we work: workflow, conventions, tools, Claude Code usage
├── PROGRESS.md        # Logbook: current status, milestones, next steps
├── IMPROVEMENT.md     # Backlog: known issues, tech debt, ideas, open questions
├── ARCHITECTURE.md    # Components, data flow, folder layout
├── GLOSSARY.md        # Business and technical terms
├── CHANGELOG.md       # One line per change, newest first, links to changes/
├── decisions/         # Architecture Decision Records: NNN-kebab-title.md
│   └── _template.md
└── changes/           # One file per meaningful modification: YYYY-MM-DD-kebab-title.md
    └── _template.md
```

## Modes (from `$ARGUMENTS`)

### `init` (or no argument and `docs/` does not exist)
1. Read `CLAUDE.md`, `README.md` and skim the repo layout to gather real facts.
2. Create every missing file of the target structure from `templates/`.
3. Fill sections with facts you found. Anything you cannot verify → write `TODO:` with a precise question. **Never invent facts.**
4. **Never overwrite an existing file.** If one exists, only add missing sections.
5. Finish with a short summary of the files you created and the TODOs left.

### `log <summary>` (or no argument and `docs/` exists)
Document the work just done (use the summary, the conversation and `git diff --stat` / `git status`):
1. Create `docs/changes/YYYY-MM-DD-<kebab-title>.md` from `templates/change.md` (today's date). Explain **what** changed, **why**, the **choices made and alternatives rejected**, and **how it was verified**.
2. Add one line at the top of `docs/CHANGELOG.md` linking to that file.
3. Update `docs/PROGRESS.md` (status, done, next steps).
4. Add any follow-up, known limitation or idea to `docs/IMPROVEMENT.md`.
5. If a structuring choice was made (tool, architecture, data model, convention), also create a decision record (see below) and link it from the change file.
6. Update `ARCHITECTURE.md`, `GLOSSARY.md` or `METHOD.md` only if the change affects them.

### `decision <title>`
Create `docs/decisions/NNN-<kebab-title>.md` from `templates/decision.md`, where NNN is the next free 3-digit number. Status `Accepted` unless the user says otherwise. Add it to the index in `docs/README.md`.

## Rules
- Write in English, concise, factual. Bullet points over prose.
- Link files with relative Markdown links.
- One change file per meaningful modification, not per edited file. Trivial edits (typos, formatting) go only in `CHANGELOG.md`.
- Do not copy code into docs; reference file paths (`src/pipeline.py`) instead.
