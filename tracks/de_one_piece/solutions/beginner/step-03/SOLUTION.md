<!-- Generated from authoring/solutions_src/beginner/step-03.md — edit the template, not this file. -->
# Solution — Step 3: CLAUDE.md

## Prompts used
```
/init
```
```
Rewrite CLAUDE.md in under 60 lines with these sections: Project (2 lines), Commands, Data (where, read-only), Glossary (bounty, crew, sea region, threat level, devil fruit, haki), Conventions, Working rules. Use docs/data_dictionary.md. No generic advice — only what is specific to this project.
```
```
Now rewrite README.md for humans: what the project does, quick start, layout, data sources. Keep it under 40 lines.
```
Test:
```
/clear
Explain this project to a data engineer joining the team.
```

## What Claude did
- `/init` explored the repo and wrote a generic CLAUDE.md (structure + commands, little business meaning).
- The rewrite added the glossary, the exact run command (`cd dbt_project && uv run dbt build`), conventions and rules such as "never modify `data/raw/`" and "never open `.env`".
- After `/clear`, the explanation was immediate and accurate — no exploration.
- Result: `files/CLAUDE.md` and `files/README.md`.

## Why it works
- CLAUDE.md is loaded in **every** session: specific facts there save exploration and prevent guesses.
- Sections with exact commands and vocabulary are directly actionable; generic advice is noise that costs context.

## Common pitfalls
- Keeping `/init`'s output as is: correct but shallow.
- Writing a 300-line CLAUDE.md: it eats context in every session. Link to `docs/` instead.
- Mixing personal preferences (language, tone) into the project CLAUDE.md: put them in `~/.claude/CLAUDE.md`.

## Variants
- Ask Claude to interview you: *"ask me 5 questions to complete CLAUDE.md"*.
- Use `/memory` to edit CLAUDE.md files directly.
