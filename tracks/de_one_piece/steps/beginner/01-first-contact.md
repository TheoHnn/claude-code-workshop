<!-- Generated from authoring/steps_src/beginner/01-first-contact.md — edit the template, not this file. -->
# Step 1 — First contact

> ⏱ ~8 min · One Piece — Marine Intelligence Pipeline · Level: beginner

## 🎯 Objective
Start Claude Code in your project, get comfortable with the handful of commands you will use all the time, and ask Claude to explain the project. Then **judge its answer**.

## 🧠 Claude Code concept
Claude Code is an **agent** running in your terminal: it reads files, runs commands and edits code in a loop until the task is done. You stay in control: it asks before acting, and you can interrupt it at any time.

| Command / key | What it does |
|---|---|
| `claude` | Start a session in the current folder |
| `/help` | List all commands |
| `/status` | Account, model, working directory |
| `/model` | Switch model |
| `/config` | Settings (theme, editor mode, ...) |
| `Esc` | Interrupt Claude |
| `Esc` `Esc` | Rewind to an earlier message |
| `Shift+Tab` | Cycle permission modes: default → accept edits → plan |
| `!<command>` | Run a shell command yourself; output goes into the conversation |
| `@<path>` | Point Claude to a specific file or folder |

## ❓ Guiding questions
1. Which model are you using? Where did you find it?
2. Ask Claude to explain the project. Which files did it open to answer? What did it **guess** rather than read?
3. Ask again, pointing it to `@dbt_project/dbt_project.yml`. What changes in the answer and in what Claude reads?
4. Start a long request, then press `Esc`. What happens to the work in progress?

## 💬 Prompt tip
❌ Weak: `explain`

✅ Strong: `Explain this project to a data engineer joining the team: data sources, main scripts, how to run it. List explicitly what you could not find or had to assume.`

Asking Claude to say what it **does not know** is the fastest way to spot guesses.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

`/status` shows the model. Watch the tool calls Claude prints (`Read`, `Bash`, ...): that is what it actually looked at.
</details>

<details><summary>💡 Hint 2</summary>

There is no `CLAUDE.md` yet: Claude starts every session knowing nothing about this project and must explore. Everything it says beyond the files it opened is an assumption.
</details>

<details><summary>✅ Solution</summary>

Read `tracks/de_one_piece/solutions/beginner/step-01/SOLUTION.md` in the workshop repo.
</details>

## ✅ Done when
- [ ] You started a session and checked your model with `/status`
- [ ] Claude explained the project, and you noted **2 things it guessed or missed**
- [ ] You interrupted Claude once with `Esc`

## 🚀 Going further
- Quit (`/exit`), then run `claude --continue`: what did Claude remember?
- Run `!git log --oneline` from inside Claude: who sees the output?
