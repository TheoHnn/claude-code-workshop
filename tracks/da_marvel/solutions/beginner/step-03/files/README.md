# MCU Report

Self-contained HTML report on MCU films and Marvel characters for the S.H.I.E.L.D. board.

## Quick start
```bash
uv sync
uv run python src/build_report.py   # writes output/report.html
```

## Layout
```
data/raw/     marvel_characters.csv, mcu_films.csv (read-only)
sql/          one query per file
src/          report builder
templates/    HTML template
docs/         data dictionary, method, decisions, improvements
```

## Data sources
- Characters: [FiveThirtyEight comic-characters](https://github.com/fivethirtyeight/data/tree/master/comic-characters), CC BY 4.0.
- Films: approximate public box office figures (Box Office Mojo / Wikipedia).

See [docs/data_dictionary.md](docs/data_dictionary.md).
