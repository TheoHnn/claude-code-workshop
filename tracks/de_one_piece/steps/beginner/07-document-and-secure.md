<!-- Generated from authoring/steps_src/beginner/07-document-and-secure.md — edit the template, not this file. -->
# Step 7 — Document, secure, wrap up

> ⏱ ~6 min · One Piece — Marine Intelligence Pipeline · Level: beginner

## 🎯 Objective
Leave the project in a state someone else (or Claude, next week) can pick up: how you work (`docs/METHOD.md`), why you made your main choice (`docs/decisions/001-*.md`), no secret in git. Then check the whole level.

## 🧠 Claude Code concept
**Documentation is context.** `docs/` is what makes the next session — yours or a colleague's — start from knowledge instead of guesses.

**Security basics:**
- **Permission modes** (`Shift+Tab`): *default* asks before edits and commands, *accept edits* auto-accepts file edits, *plan* changes nothing. Never use `--dangerously-skip-permissions` on your own machine.
- **What Claude reads is sent to the model.** If it opens `.env`, your secrets leave your machine. Same for customer data.
- **Read every diff and every command** before approving — especially `rm`, `git push`, anything touching credentials.

## ❓ Guiding questions
1. There is a `.env` file in your project. Is it committed? Has Claude read it during this session?
2. Ask Claude: *"which files should you never read in this project, and how could I enforce it?"* (You will build the answer at the Intermediate level.)
3. What is the **one** decision of this project a newcomer must understand? Write it as a decision record.
4. What did you learn about working with Claude that you want to keep? Put it in `docs/METHOD.md`.

## 💬 Prompt tip
❌ Weak: `write some docs`

✅ Strong: `Create docs/METHOD.md (how we work on this project: workflow, verification checklist, security rules — max 40 lines) and docs/decisions/001-<title>.md (context, options, decision, consequences) for the main choice we made in step 6. Use what we did in this session; don't invent anything.`

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

`git ls-files .env` tells you if `.env` is tracked. `.gitignore` should list it.
</details>

<details><summary>💡 Hint 2</summary>

A decision record answers: what problem, which options, what we chose, what it costs us. Half a page is enough.
</details>

<details><summary>✅ Solution</summary>

`tracks/de_one_piece/solutions/beginner/step-07/SOLUTION.md` — or `uv run workshop.py skip --step 7`.
</details>

## ✅ Done when
- [ ] `docs/METHOD.md` and at least one `docs/decisions/*.md`
- [ ] `.env` is not committed
- [ ] Committed (e.g. `docs: add method and decision record`)
- [ ] From the **workshop repo**: `uv run workshop.py check` → all green 🎉

## 🚀 Going further
- Next: the **Intermediate** level (`uv run workshop.py tracks` shows when it is available) — skills, hooks, subagents, permissions.
- Look back at Step 1: how different is a session now, with CLAUDE.md and docs?
