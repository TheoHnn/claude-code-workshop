<!-- Generated from authoring/solutions_src/beginner/step-05.md — edit the template, not this file. -->
# Solution — Step 5: Plan, then build

## Prompts used
`Shift+Tab` until *plan mode*, then:
```
Plan a baseline: src/eda.py (data summary + 2 figures saved in reports/figures/), and src/train.py (features from both Pokémon's stats, logistic regression, accuracy on a hold-out set saved to reports/metrics.json as {"accuracy": ...}). Show me the plan and the list of features before writing code.
```
Review, amend (*"…"*), approve, then:
```
Run uv run python src/train.py and fix any error. Explain each fix in one sentence.
```

## What Claude did
- `src/eda.py`: `describe()`, stat histograms, win rate by speed difference → 2 PNG files.
- `src/train.py`: merged both Pokémon's stats on the battles, kept the other battle columns as features, logistic regression, 80/20 split.
- Accuracy: **~0.99**. Result: `files/src/`.

## Why it works
- Plan mode separates **thinking** from **doing**: you correct the approach when it is cheap.
- Asking for the column types / features / KPI definitions *in the plan* exposes Claude's assumptions before they become code.

## ⚠️ Not done yet
This result **runs** — that does not make it **right**. Keep it as is and go to Step 6.

## Common pitfalls
- Approving the plan without reading it.
- Switching to *accept edits* too early, then not reading what changed.
- Accepting an error fix you don't understand (e.g. a test deleted to make the build green).

## Variants
- `/plan` or starting Claude with `claude --permission-mode plan`.
- Ask for the plan as a checklist in a file (`docs/plan.md`) to keep track across sessions.
