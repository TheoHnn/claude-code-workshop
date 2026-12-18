# Battle Predictor

Predict which Pokémon wins a battle from base stats and types.

## Quick start
```bash
uv sync
uv run python src/eda.py      # figures in reports/figures/
uv run python src/train.py    # metrics in reports/metrics.json
```

## Layout
```
data/raw/      pokemon.csv, combats.csv, type_chart.csv (read-only)
src/           data loading, EDA, training
reports/       metrics and figures
docs/          data dictionary, method, decisions, improvements
```

## Data
Pokémon stats and types: [PokéAPI](https://github.com/PokeAPI/pokeapi) (BSD-3-Clause). Battles: simulated. See [docs/data_dictionary.md](docs/data_dictionary.md).
