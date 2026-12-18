# Solution — Step 7: Document, secure, wrap up

## Prompts used
```
Create docs/METHOD.md (how we work on this project: workflow, verification checklist, security rules — max 40 lines) and docs/decisions/001-<title>.md (context, options, decision, consequences) for the main choice we made in step 6. Use what we did in this session; don't invent anything.
```
```
Is .env committed? Which files should you never read in this project, and how could I enforce it?
```
```
Commit with a conventional commit message.
```
Then, from the workshop repo:
```
uv run workshop.py check
```

## What Claude did
- Wrote `docs/METHOD.md` (workflow, verification checklist, security) and a decision record about {% if track.short == "de" %}the silver cleaning rules{% elif track.short == "ds" %}the baseline features and evaluation protocol{% else %}the cleaned-views layer{% endif %}.
- Confirmed `.env` is ignored by git (`git check-ignore .env`) — ideally **without opening it**.
- Suggested a permission rule `deny: Read(./.env)` in `.claude/settings.json` — that is the Intermediate level.
- Result: `files/docs/`.

## Why it works
- METHOD.md and decision records are context for the next session: Claude (and colleagues) start from your choices, not from guesses.
- Asking *how to enforce* a rule leads from good intentions to mechanisms (permissions, hooks).

## Common pitfalls
- Asking Claude "what's in .env?" — it will read it, and the secrets are sent to the model.
- Documentation that describes intentions instead of what was actually done.
- `git add -A` without checking `git status` first.

## Variants
- Ask Claude to write the decision record **before** implementing next time: it becomes a design review.
