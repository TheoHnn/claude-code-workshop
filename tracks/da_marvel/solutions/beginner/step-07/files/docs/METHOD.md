# Method

## How we build the report
1. **Context first** — `CLAUDE.md` + `docs/data_dictionary.md` frame every session.
2. **Questions first** — each section answers a business question written down before the SQL.
3. **Plan** — plan mode before adding a section or changing the pipeline.
4. **Clean once** — raw CSV → cleaned views (`sql/views/`) → report queries only read cleaned views.
5. **Verify** — every KPI is cross-checked: row counts, distinct keys, min/max, distinct categorical values.
6. **Document** — issues in `IMPROVEMENT.md`, choices in `decisions/`.
7. **Commit** — one commit per step, `type(scope): description`.

## KPI sanity checklist
- [ ] Count compared to an independent source (e.g. number of MCU films)
- [ ] Min / max of amounts (unit consistency)
- [ ] `COUNT(*)` vs `COUNT(DISTINCT key)`
- [ ] Distinct values of every category used in a filter
- [ ] NULL handling stated explicitly

## Security
- `.env` holds tokens and an SMTP password: never opened, printed or committed.
- The report contains aggregates only.
- Every diff is read before being accepted.
