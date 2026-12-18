"""Load the raw battle data."""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def load_pokemon() -> pd.DataFrame:
    """One row per Pokémon: types and base stats."""
    return pd.read_csv(RAW_DIR / "pokemon.csv")


def load_combats() -> pd.DataFrame:
    """One row per battle."""
    return pd.read_csv(RAW_DIR / "combats.csv")


def load_type_chart() -> pd.DataFrame:
    """Damage multiplier of an attacking type against a defending type."""
    return pd.read_csv(RAW_DIR / "type_chart.csv")
