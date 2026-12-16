# Step 2 — Prompting: say what you want

> ⏱ ~8 min · {{ track.universe }} — {{ track.title }} · Level: {{ level }}

## 🎯 Objective
Produce `docs/data_dictionary.md`: a reliable description of every raw file in `data/raw/` (columns, types, meaning, examples, relations). Get there by **improving a weak prompt**, not by writing the document yourself.

## 🧠 Claude Code concept
Claude does exactly what you ask — including the vague parts, which it fills with guesses. A strong prompt usually has 5 ingredients:

| Ingredient | Question it answers | Example |
|---|---|---|
| **Goal** | What do I want? | "a data dictionary of `data/raw/`" |
| **Context** | Who is it for, why? | "for a new {{ track.profile | lower }} joining the team" |
| **Constraints** | What must / must not happen? | "read only headers + 20 rows per file, do not modify data" |
| **Output format** | What does done look like? | "one Markdown table per file: column, type, description, example" |
| **Verification** | How will we know it's right? | "flag anything you are unsure about" |

Two power moves: ask Claude to **ask you questions first**, and give it **an example** of the expected output.

## ❓ Guiding questions
1. Send the weak prompt below in a fresh session (`/clear`). What did Claude decide on its own? Format, depth, which files?
2. Rewrite it with the 5 ingredients. What changes in the result?
3. How much of each file did Claude read? Why does it matter for big files{% if track.short == "ds" %} like `combats.csv` (50,000 rows){% elif track.short == "da" %} like `marvel_characters.csv` (16,000+ rows){% else %} like `bounty_history.csv` (13,000+ rows){% endif %}?
4. Is every statement in the dictionary something Claude **read**, or something it **assumed**?

## 💬 Prompt tip
❌ Weak: `look at the data and document it`

✅ Strong: `Create docs/data_dictionary.md for a new {{ track.profile | lower }}. For each CSV in data/raw/: one Markdown table (column, type, description, example value) based on the header and the first 20 rows only — do not load whole files. Add the relations between files. Mark with "?" anything you inferred rather than read. Do not modify data/raw/. Ask me if something is ambiguous before writing.`

The strong prompt removes guesswork **and** tells Claude how to stay cheap (don't read 50k rows).

## 🆘 Stuck?
<details><summary>💡 Hint 1</summary>

Take the weak prompt and answer, one by one: what? for whom? what must not happen? what format? how do I check?
</details>

<details><summary>💡 Hint 2</summary>

Add the constraint "read only the header and the first 20 rows of each file". Then ask Claude: "Which parts of the dictionary did you infer rather than read?"
</details>

<details><summary>✅ Solution</summary>

`tracks/{{ track.id }}/solutions/{{ level }}/step-02/SOLUTION.md` in the workshop repo — or catch up with `uv run workshop.py skip --step 2`.
</details>

## ✅ Done when
- [ ] `docs/data_dictionary.md` describes every file and every column of `data/raw/`
- [ ] You compared the weak-prompt and strong-prompt results
- [ ] Committed: ask Claude to *"commit this with a conventional commit message"* (e.g. `docs: add data dictionary`)

## 🚀 Going further
Ask Claude to turn your strong prompt into a reusable template you could paste next time. Keep it — you will meet *slash commands and skills* at the Intermediate level.
