# Solution — Step 4: Managing context

No files: this step builds habits.

## Commands used
```
/context
```
```
Show me the first 5 rows of {% if track.short == "ds" %}data/raw/combats.csv{% elif track.short == "da" %}data/raw/marvel_characters.csv{% else %}data/raw/bounty_history.csv{% endif %} with a shell command.
```
```
/context
/compact keep only the decisions about the data dictionary and CLAUDE.md
/clear
What are the main commands of this project?
```

## What you should observe
- `/context`: system prompt and tools take a fixed share; **messages and tool results** grow with the session. CLAUDE.md is small but present every time.
- Reading 5 rows costs little; reading the whole file{% if track.short == "ds" %} (50,000 rows){% elif track.short == "da" %} (16,000+ rows){% else %} (13,000+ rows){% endif %} would fill a large part of the window for no benefit.
- `/compact` with instructions keeps what you asked for; details of earlier exchanges are gone.
- After `/clear`, Claude still answers about commands: they come from **CLAUDE.md**, reloaded automatically.

## Why it matters
- A full context means slower answers, higher cost and forgotten instructions.
- Rule of thumb: `/clear` between unrelated tasks, `/compact` inside a long task, `@file` instead of "read everything".

## Common pitfalls
- Never clearing: a 2-hour session mixing 5 topics gives worse answers than 5 short ones.
- `/compact` without instructions: you don't choose what survives.

## Variants
- `claude --continue` reopens the last conversation; `/resume` lets you pick one.
