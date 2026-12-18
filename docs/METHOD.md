# Method

## Workflow
1. Understand: read context (`CLAUDE.md`, `docs/`, `framing/workshop_plan.md`), ask questions.
2. Frame before building: no code until the framing is validated by the workshop owner; no big initiative without asking first.
3. Plan: plan mode for any non-trivial change, review the plan before executing.
4. Implement: small steps, one concern at a time.
5. Verify: run tests / checks, inspect outputs — never trust a result unchecked.
6. Document: `/project-docs log` (enforced by the `docs_guard` hook), then commit.

## Conventions
- Language: all workshop content in English (instructions, code, docs, slides). Framing document is in French.
- Python: snake_case, Google-style docstrings on public functions, type hints encouraged.
- SQL: uppercase keywords, snake_case names, explicit aliases, no `SELECT *` in marts.
- Git: `type(scope): description` — types `feat`, `fix`, `refactor`, `docs`, `test`.
- Never modify `data/raw/` by hand.

## Tools
| Tool | Usage |
|---|---|
| Python 3.12 | Runtime, pinned in `.python-version` |
| uv | Environment and dependency management (`.venv/`, `uv.lock`) |
| pytest + ruff | Tests (`uv run --no-sync pytest -q`) and lint (`uv run --no-sync ruff check .`) |
| Jinja2 | Shared step templates (`authoring/build_steps.py`) |
| dbt + DuckDB | Data Engineering track |
| pandas, scikit-learn, Streamlit | Data Science track |
| DuckDB, Plotly | Data Analyst track |

## Working with Claude Code
- Context files: `CLAUDE.md`, `docs/`, `framing/workshop_plan.md`
- Skills: `project-docs` (`.claude/skills/project-docs/`)
- Hooks: `docs_guard.py` (PostToolUse record + Stop check)
- Agents: none yet

## Definition of Done
- [ ] Tests / checks pass
- [ ] Output verified manually
- [ ] Docs updated (change file + changelog + progress)
- [ ] Committed
