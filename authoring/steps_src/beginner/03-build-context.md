# Step 3 — Build the project's memory: CLAUDE.md

> ⏱ ~10 min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
Give Claude a **CLAUDE.md** that makes every future session start informed: what the project is, how to run it, the business vocabulary, your conventions and working rules. Then rewrite the `README.md` for humans.

## 🧠 Claude Code concept
`CLAUDE.md` is loaded **automatically at the start of every session**. It is the cheapest way to stop repeating yourself. Several levels stack up:

| File | Scope | Typical content |
|---|---|---|
| `~/.claude/CLAUDE.md` | You, every project | Your personal preferences (language, style) |
| `./CLAUDE.md` | This project, shared via git | Commands, glossary, conventions, rules |
| `./CLAUDE.local.md` | This project, only you (gitignored) | Personal notes for this repo |

- `/init` drafts a CLAUDE.md by exploring the repo — a **starting point**, not a finished product.
- `/memory` opens the memory files to view or edit them. Claude can also save things it learns (auto memory) — check what it saved.
- Keep it short and factual: everything in it costs context in **every** session.

## ❓ Guiding questions
1. Run `/init`. What did it get right? What is missing (business vocabulary, the *why*, your rules)?
2. What would a new teammate need on day one? What does Claude need that a human doesn't (and vice versa)?
3. Which rules do you want Claude to **always** follow (e.g. never touch `data/raw/`, how to run things, naming)?
4. Open `/memory`: which files are loaded? Is there a user-level CLAUDE.md on your machine?

## 💬 Prompt tip
❌ Weak: `/init` and accept as is.

✅ Strong: after `/init`: `Rewrite CLAUDE.md in under 60 lines with these sections: Project (2 lines), Commands, Data (where, read-only), Glossary ({% if track.short == "de" %}bounty, crew, sea region, threat level, devil fruit, haki{% elif track.short == "ds" %}base stats, types, type chart, legendary, target{% else %}MCU, phase, box office, alignment, appearances{% endif %}), Conventions, Working rules. Use docs/data_dictionary.md. No generic advice — only what is specific to this project.`

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Good CLAUDE.md content is **specific and actionable**: exact commands (`{{ track.vars.run_command }}`), exact paths, exact vocabulary. "Write clean code" is useless; "UPPERCASE SQL keywords" is useful.
</details>

<details><summary>💡 Hint 2</summary>

Test it: `/clear`, then ask the question from Step 1 again ("Explain this project..."). The answer should now be fast, precise and without guesses.
</details>

<details><summary>✅ Solution</summary>

`tracks/{{ track.id }}/solutions/{{ level }}/step-03/SOLUTION.md` — or `uv run workshop.py skip --step 3`.
</details>

## ✅ Done when
- [ ] `CLAUDE.md` (15+ lines): project, commands, glossary, conventions, working rules
- [ ] `README.md` rewritten for humans (quick start, layout, data sources)
- [ ] After `/clear`, Claude explains the project correctly without exploring
- [ ] Committed (e.g. `docs: add CLAUDE.md and rewrite README`)

## 🚀 Going further
Create `~/.claude/CLAUDE.md` with 3 personal preferences (e.g. "answer in French", "always show a plan before editing more than 2 files"). They will follow you in every project.
