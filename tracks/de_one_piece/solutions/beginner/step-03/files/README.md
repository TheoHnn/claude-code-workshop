# Marine Intelligence Pipeline

dbt + DuckDB pipeline that turns raw Marine intelligence files (crews, pirates, bounty history) into clean, tested tables for the Marine HQ dashboard.

## Quick start
```bash
uv sync                      # install dependencies
cd dbt_project
uv run dbt build             # build and test every model
```

## Project layout
```
data/raw/            raw CSV extracts (read-only)
dbt_project/
  models/bronze/     raw files loaded as text
  models/silver/     typed, cleaned, tested tables
docs/                data dictionary, method, decisions, improvements
```

## Data
See [docs/data_dictionary.md](docs/data_dictionary.md).

## Contributing
Conventions and working rules: [CLAUDE.md](CLAUDE.md).
