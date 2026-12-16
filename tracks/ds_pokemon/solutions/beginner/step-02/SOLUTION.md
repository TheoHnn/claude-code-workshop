<!-- Generated from authoring/solutions_src/beginner/step-02.md — edit the template, not this file. -->
# Solution — Step 2: Prompting

## Prompts used
Weak (for comparison, in a fresh session):
```
look at the data and document it
```
Strong:
```
Create docs/data_dictionary.md for a new data scientist. For each CSV in data/raw/: one Markdown table (column, type, description, example value) based on the header and the first 20 rows only — do not load whole files. Add the relations between files. Mark with "?" anything you inferred rather than read. Do not modify data/raw/. Ask me if something is ambiguous before writing.
```
Then:
```
Which parts of the dictionary did you infer rather than read? Commit this with a conventional commit message.
```

## What Claude did
- Weak prompt: a summary in the chat (no file), or a file with an arbitrary format; sometimes it loaded full files.
- Strong prompt: read headers + samples with a shell command (`head`) or a small script, wrote one table per file, listed relations, flagged uncertain descriptions.
- Result: `docs/data_dictionary.md` (see `files/docs/data_dictionary.md`).

## Why it works
| Ingredient | In the prompt |
|---|---|
| Goal | `docs/data_dictionary.md` |
| Context | for a new data scientist |
| Constraints | headers + 20 rows, don't modify data |
| Format | one table per file, 4 columns |
| Verification | mark inferences with "?", ask if ambiguous |

## Common pitfalls
- Accepting types as facts: a column that *looks* numeric in 20 rows may not be numeric everywhere.
- Forgetting the read-only constraint: Claude may "clean" a file while documenting it.

## Variants
- Give an example row of the expected table: Claude copies the format exactly.
- Ask Claude to ask you 3 questions first, then write.
