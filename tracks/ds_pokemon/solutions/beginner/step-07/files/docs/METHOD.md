# Method

## How we work on the model
1. **Context first** — `CLAUDE.md` + `docs/data_dictionary.md` frame every session.
2. **Explore before modelling** — `src/eda.py`: distributions, target balance, simple relationships.
3. **Plan** — plan mode before changing features or the model.
4. **Baseline** — logistic regression vs a dummy classifier, 5-fold cross-validation.
5. **Verify** — question every result: is it too good? Which features drive it? Could a feature be known only after the battle?
6. **Document** — results and issues in `IMPROVEMENT.md`, choices in `decisions/`, metrics in `reports/metrics.json`.
7. **Commit** — one commit per step, `type(scope): description`.

## Red flags checklist
- [ ] Accuracy far above the dummy baseline on a noisy problem (> 95%)
- [ ] A single feature explains almost everything
- [ ] A feature describing the *outcome* (HP left, duration, score)
- [ ] Duplicated or degenerate rows (self-battles)
- [ ] Joins on non-unique keys

## Security
- `.env` holds API tokens: never opened, printed or committed.
- No raw data sent outside the machine; share metrics and figures only.
- Every diff is read before being accepted.
