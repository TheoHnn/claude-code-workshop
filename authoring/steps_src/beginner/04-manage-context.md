# Step 4 — Manage the context window

> ⏱ ~8 min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
See what fills Claude's context, and learn when to **clear**, **compact** or **resume** a conversation. No file to produce: this step is about habits.

## 🧠 Claude Code concept
Everything Claude knows in a session lives in its **context window**: system prompt, CLAUDE.md, every message, every file read, every command output. When it fills up, quality drops and Claude starts forgetting early details.

| Command | What it does | When |
|---|---|---|
| `/context` | Shows what uses the context and how much is left | Regularly, and before a big task |
| `/clear` | Starts fresh (CLAUDE.md is reloaded) | Switching to an unrelated task |
| `/compact [instructions]` | Summarises the conversation to free space | Long task, you want to keep the thread |
| `/resume` · `claude --continue` | Reopen a previous conversation | Coming back after a break |
| `@file` | Brings exactly one file into context | Instead of "read everything" |

## ❓ Guiding questions
1. Run `/context`. How much space does your CLAUDE.md take? And the rest of the session so far?
2. Ask Claude to show you a few rows of {% if track.short == "ds" %}`data/raw/combats.csv`{% elif track.short == "da" %}`data/raw/marvel_characters.csv`{% else %}`data/raw/bounty_history.csv`{% endif %}, then run `/context` again. What would happen if it read the **whole** file?
3. Run `/compact keep only the decisions about the data dictionary and CLAUDE.md`. What survived? What was lost?
4. `/clear`, then ask a question about the project. What does Claude still know, and why?

## 💬 Prompt tip
❌ Weak: `read all the files and tell me what's wrong`

✅ Strong: `Using @docs/data_dictionary.md only, list the 3 most likely data quality risks. Don't open the CSV files yet.`

Point Claude to **the right file** instead of letting it read everything — faster, cheaper, and more accurate.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

`/context` shows a breakdown by category. Messages and tool results (file reads, command outputs) are usually the biggest.
</details>

<details><summary>💡 Hint 2</summary>

After `/clear`, Claude still knows what is in `CLAUDE.md` (reloaded automatically) and nothing from the conversation. That is why Step 3 matters.
</details>

<details><summary>✅ Solution</summary>

`tracks/{{ track.id }}/solutions/{{ level }}/step-04/SOLUTION.md`. No files to catch up on for this step.
</details>

## ✅ Done when
- [ ] You used `/context` and can say what takes the most space
- [ ] You used `/compact` **with instructions** and checked what survived
- [ ] You used `/clear` and verified that CLAUDE.md is still known
- [ ] You know how to come back to a conversation (`/resume` or `claude --continue`)

## 🚀 Going further
Add a short "Context tips" section to your CLAUDE.md (e.g. "never load full CSVs; use `head` or DuckDB `DESCRIBE`"). Commit it.
