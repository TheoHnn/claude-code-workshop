# Step format

Every step follows the same structure so participants always know where to look.
Write steps as **Jinja templates** in `authoring/steps_src/<level>/NN-slug.md`, then build with
`uv run python -m authoring.build_steps`. Never edit `tracks/*/steps/` by hand.

## Template variables
| Variable | Example |
|---|---|
| `track.short` | `de`, `ds`, `da` |
| `track.title` / `track.universe` / `track.profile` | `Marine Intelligence Pipeline` / `One Piece` / `Data Engineer` |
| `track.stack` | `["Python", "dbt", "DuckDB"]` |
| `track.vars.<name>` | anything from the `[vars]` table of `tracks/<id>/track.toml` |
| `level` | `beginner` |

Track variants: `{% if track.short == "de" %} ... {% elif track.short == "ds" %} ... {% endif %}`.
A template that renders empty for a track is skipped for that track.

## Skeleton

```markdown
# Step N — Title

> ⏱ ~X min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
What to obtain — never how to obtain it.

## 🧠 Claude Code concept
The notion practised, 3–5 lines (+ a small table of commands if useful).

## ❓ Guiding questions
3–4 questions that make the participant think and observe.

## 💬 Prompt tip
❌ Weak: ...
✅ Strong: ...
Why the strong one works, in one line.

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary> Nudge in the right direction. </details>
<details><summary>💡 Hint 2</summary> More precise, almost the answer. </details>
<details><summary>✅ Solution</summary> Where to read the solution + `workshop.py skip --step N`. </details>

## ✅ Done when
- [ ] Verifiable criteria (files, command output, commits).

## 🚀 Going further
Optional extras for fast participants.
```

## Solution format — `tracks/<id>/solutions/<level>/step-NN/`
```
step-NN/
├── SOLUTION.md   # prompts used, result, why these prompts work, pitfalls
└── files/        # files overlaid on the workspace by `workshop.py skip --step N`
```

`SOLUTION.md` sections: **Prompts used** (verbatim, in order) · **What Claude did** · **Why it works** · **Common pitfalls** · **Variants** (other valid approaches).

## Writing rules
- English, second person, short sentences.
- Never announce hidden data defects.
- Every step ends with a commit (from Step 2 onwards).
- Times are indicative; a level must fit ~55 min for an average participant.
