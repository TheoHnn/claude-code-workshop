# Method

## How we work on this pipeline
1. **Context first** — `CLAUDE.md` + `docs/data_dictionary.md` are read at the start of every session.
2. **Plan** — plan mode for any change touching more than one model; review the plan before accepting.
3. **Build** — one layer at a time (`bronze` → `silver`), one model per entity.
4. **Verify** — `dbt build` must be green, *and* we check row counts, distinct keys, NULLs after casts and value lists. Green tests only prove what they test.
5. **Document** — data issues in `IMPROVEMENT.md`, structuring choices in `decisions/`.
6. **Commit** — one commit per step, `type(scope): description`.

## Verification checklist for a new model
- [ ] Row count compared to the source (and explained if different)
- [ ] `COUNT(*)` vs `COUNT(DISTINCT key)`
- [ ] NULLs introduced by casts
- [ ] Distinct values of categorical columns
- [ ] Min / max of dates and amounts

## Security
- `.env` holds API tokens: never opened, printed or committed (it is in `.gitignore`).
- Raw data stays local; only aggregates leave the machine.
- Every diff is read before being accepted.
