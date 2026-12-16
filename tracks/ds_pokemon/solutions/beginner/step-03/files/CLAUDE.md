# CLAUDE.md — Battle Predictor

## Project
Predict the winner of a Pokémon battle from the two Pokémon's base stats and types.
Target: `first_wins = winner == first_pokemon`. Deliverable: an evaluated model, later served in a Streamlit app.

## Commands
```bash
uv run python src/eda.py      # exploratory figures → reports/figures/
uv run python src/train.py    # train + evaluate → reports/metrics.json
```

## Code layout
- `src/data.py` — loaders (the only place that reads `data/raw/`)
- `src/eda.py` — exploration, figures
- `src/train.py` — features, model, evaluation
- `data/raw/` — **read-only** raw data; dictionary in `docs/data_dictionary.md`

## Glossary
| Term | Meaning |
|---|---|
| Base stats | hp, attack, defense, sp_attack, sp_defense, speed |
| Type | Elemental type (Fire, Water...); a Pokémon has 1 or 2 |
| Type chart | Damage multiplier of an attacking type vs a defending type |
| Legendary | Rare, usually much stronger Pokémon |

## ML conventions
- Python scripts only (no notebooks), Google-style docstrings, type hints.
- Fixed `random_state=42`; report mean ± std over 5-fold cross-validation.
- Always compare to a dummy baseline.
- Join Pokémon on `pokemon_id`, never on `name`.

## Working rules
- Plan before changing features or the model.
- Never modify `data/raw/`; never open `.env`.
- Log experiments and choices in `docs/`; commit with `type(scope): description`.
