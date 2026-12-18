<!-- Generated from authoring/solutions_src/beginner/step-01.md — edit the template, not this file. -->
# Solution — Step 1: First contact

## Prompts used
```
/status
```
```
Explain this project to a data engineer joining the team: data sources, main scripts, how to run it. List explicitly what you could not find or had to assume.
```
```
Same question, but base your answer on @dbt_project/dbt_project.yml first.
```

## What Claude did
- Listed the folder, opened a few files (`README.md`, `pyproject.toml`, `dbt_project/`), sometimes the head of a CSV.
- Produced a plausible description — partly **inferred** from file names: the README is almost empty and there is no CLAUDE.md.
- With `@dbt_project/dbt_project.yml`, it started from that file and the answer became more concrete.

## Why it works
- Asking for *what you could not find* forces Claude to separate facts from guesses.
- `@file` puts a file directly in context: no exploration needed, fewer wrong turns.

## Common pitfalls
- Trusting the first explanation: it sounds confident even when it is guessed.
- Letting Claude read entire CSV files to "understand the data" — slow and expensive (see Step 4).

## Variants
- `Give me a 5-line summary, then a list of open questions` — good for any new repo.
