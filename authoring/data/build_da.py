"""DA track — Marvel "MCU Report" data.

* Characters: FiveThirtyEight `comic-characters/marvel-wikia-data.csv`
  (CC BY 4.0, https://github.com/fivethirtyeight/data/tree/master/comic-characters).
* Films: MCU theatrical releases with approximate worldwide box office and
  budget in USD, rounded, compiled from public sources (Box Office Mojo,
  Wikipedia). Good enough for a training dataset, not for financial use.

Hidden defects are injected afterwards and recorded in the facilitator registry.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from authoring.data.common import download, open_registry, raw_data_dir, save_registry, write_csv
from authoring.defects import Defect, DefectRegistry, inject_duplicates, inject_value_variants

TRACK_ID = "da_marvel"
SEED = 1963
MARVEL_URL = "https://raw.githubusercontent.com/fivethirtyeight/data/master/comic-characters/marvel-wikia-data.csv"

# title, release_date, phase, worldwide box office (USD millions), budget (USD millions)
MCU_FILMS = [
    ("Iron Man", "2008-05-02", 1, 585.8, 140),
    ("The Incredible Hulk", "2008-06-13", 1, 264.8, 150),
    ("Iron Man 2", "2010-05-07", 1, 623.9, 200),
    ("Thor", "2011-05-06", 1, 449.3, 150),
    ("Captain America: The First Avenger", "2011-07-22", 1, 370.6, 140),
    ("The Avengers", "2012-05-04", 1, 1518.8, 220),
    ("Iron Man 3", "2013-05-03", 2, 1215.4, 200),
    ("Thor: The Dark World", "2013-11-08", 2, 644.8, 170),
    ("Captain America: The Winter Soldier", "2014-04-04", 2, 714.4, 170),
    ("Guardians of the Galaxy", "2014-08-01", 2, 773.3, 170),
    ("Avengers: Age of Ultron", "2015-05-01", 2, 1402.8, 365),
    ("Ant-Man", "2015-07-17", 2, 519.3, 130),
    ("Captain America: Civil War", "2016-05-06", 3, 1153.3, 250),
    ("Doctor Strange", "2016-11-04", 3, 677.7, 165),
    ("Guardians of the Galaxy Vol. 2", "2017-05-05", 3, 863.8, 200),
    ("Spider-Man: Homecoming", "2017-07-07", 3, 880.2, 175),
    ("Thor: Ragnarok", "2017-11-03", 3, 854.0, 180),
    ("Black Panther", "2018-02-16", 3, 1349.9, 200),
    ("Avengers: Infinity War", "2018-04-27", 3, 2052.4, 325),
    ("Ant-Man and the Wasp", "2018-07-06", 3, 622.7, 162),
    ("Captain Marvel", "2019-03-08", 3, 1131.4, 175),
    ("Avengers: Endgame", "2019-04-26", 3, 2799.4, 356),
    ("Spider-Man: Far From Home", "2019-07-02", 3, 1132.0, 160),
    ("Black Widow", "2021-07-09", 4, 379.8, 200),
    ("Shang-Chi and the Legend of the Ten Rings", "2021-09-03", 4, 432.2, 150),
    ("Eternals", "2021-11-05", 4, 402.1, 200),
    ("Spider-Man: No Way Home", "2021-12-17", 4, 1921.8, 200),
    ("Doctor Strange in the Multiverse of Madness", "2022-05-06", 4, 955.8, 200),
    ("Thor: Love and Thunder", "2022-07-08", 4, 760.9, 250),
    ("Black Panther: Wakanda Forever", "2022-11-11", 4, 859.2, 250),
    ("Ant-Man and the Wasp: Quantumania", "2023-02-17", 5, 476.1, 200),
    ("Guardians of the Galaxy Vol. 3", "2023-05-05", 5, 845.6, 250),
    ("The Marvels", "2023-11-10", 5, 206.1, 270),
    ("Deadpool & Wolverine", "2024-07-26", 5, 1338.1, 200),
    ("Captain America: Brave New World", "2025-02-14", 6, 415.1, 180),
]


def build_films() -> pd.DataFrame:
    """MCU films with box office and budget in full USD."""
    return pd.DataFrame([
        {
            "film_id": index,
            "title": title,
            "release_date": release_date,
            "phase": phase,
            "box_office_worldwide": int(round(box_office * 1_000_000, -5)),
            "budget": int(budget * 1_000_000),
        }
        for index, (title, release_date, phase, box_office, budget) in enumerate(MCU_FILMS, start=1)
    ])


def inject_defects(rng: np.random.Generator, characters: pd.DataFrame, films: pd.DataFrame,
                   registry: DefectRegistry) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Inject the Beginner hidden defects and record them."""

    def record(defect_id, table, column, kind, description, rows, how, revealed="Step 6"):
        registry.record(Defect(id=defect_id, track=TRACK_ID, level="beginner", table=table, column=column,
                               kind=kind, description=description, affected_rows=rows,
                               how_to_detect=how, revealed_at=revealed))

    films = films.copy()
    in_millions = rng.choice(films.index, size=7, replace=False)
    films["box_office_worldwide"] = films["box_office_worldwide"].astype(float)
    films.loc[in_millions, "box_office_worldwide"] = (films.loc[in_millions, "box_office_worldwide"] / 1e6).round(1)
    record("DA-B-001", "mcu_films.csv", "box_office_worldwide", "format",
           "Some box office values are in millions of USD (e.g. `2799.4`) instead of USD",
           len(in_millions), "`MIN(box_office_worldwide)` is tiny; sort ascending; ratio to budget < 0.01")

    def strip_title(rows: pd.DataFrame) -> pd.DataFrame:
        rows = rows.copy()
        rows["title"] = rows["title"].str.replace(":", "", regex=False).str.replace("The ", "", regex=False)
        rows["film_id"] = rows["film_id"] + 100
        return rows

    big_films = films[films["box_office_worldwide"] > 1e9]
    duplicated = big_films.sample(n=2, random_state=int(rng.integers(0, 2**31)))
    films = pd.concat([films, strip_title(duplicated)], ignore_index=True).sort_values("release_date")
    record("DA-B-002", "mcu_films.csv", "title", "duplicate",
           "Two blockbusters listed twice under a slightly different title and a new film_id",
           len(duplicated), "Same release_date twice; `COUNT(*)` = 37 films instead of 35; total box office inflated")

    characters, count = inject_duplicates(characters, rng, 0.01)
    record("DA-B-003", "marvel_characters.csv", "page_id", "duplicate",
           "Exact duplicate character rows (same page_id)",
           count, "`COUNT(*)` vs `COUNT(DISTINCT page_id)`")

    variants = {"Living Characters": ["Alive", "alive", "Living"], "Deceased Characters": ["Dead", "deceased"]}
    characters, count = inject_value_variants(characters, "ALIVE", rng, 0.05, variants)
    record("DA-B-004", "marvel_characters.csv", "ALIVE", "typo",
           "Alive/deceased status spelled 7 different ways",
           count, "`GROUP BY ALIVE` shows more than 2 values (+ NULL)")

    record("DA-B-005", "marvel_characters.csv", "Year", "format",
           "Natural (not injected): Year is a float (`1962.0`) with missing values; APPEARANCES has NULLs",
           int(characters["Year"].isna().sum()), "Schema inference shows DOUBLE; AVG/COUNT ignore NULLs silently")
    return characters, films.reset_index(drop=True)


def build(registry: DefectRegistry) -> dict[str, int]:
    """Build the DA Beginner raw data; returns row counts per file."""
    rng = np.random.default_rng(SEED)
    characters = pd.read_csv(download(MARVEL_URL, "fivethirtyeight_marvel-wikia-data.csv"))
    films = build_films()
    characters, films = inject_defects(rng, characters, films, registry)

    output = raw_data_dir(TRACK_ID)
    write_csv(characters, output / "marvel_characters.csv")
    write_csv(films, output / "mcu_films.csv")
    return {"marvel_characters.csv": len(characters), "mcu_films.csv": len(films)}


if __name__ == "__main__":
    shared_registry = open_registry()
    print(build(shared_registry))
    save_registry(shared_registry)
