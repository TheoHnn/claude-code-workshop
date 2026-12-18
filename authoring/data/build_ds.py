"""DS track — Pokémon "Battle Predictor" data.

Real Pokémon stats and types from the PokéAPI CSV dumps (BSD-3-Clause,
https://github.com/PokeAPI/pokeapi). Battles are simulated with a fixed seed
from stats + type effectiveness + randomness, so the target is controlled.
Hidden defects are injected afterwards and recorded in the facilitator registry.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from authoring.data.common import download, open_registry, raw_data_dir, save_registry, write_csv
from authoring.defects import Defect, DefectRegistry

TRACK_ID = "ds_pokemon"
SEED = 151
N_BATTLES = 50_000
POKEAPI = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/"
STAT_COLUMNS = {1: "hp", 2: "attack", 3: "defense", 4: "sp_attack", 5: "sp_defense", 6: "speed"}


def _read(name: str) -> pd.DataFrame:
    return pd.read_csv(download(POKEAPI + name, f"pokeapi_{name}"))


def build_pokemon() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (pokemon table, type chart) from PokéAPI dumps."""
    pokemon = _read("pokemon.csv")
    species = _read("pokemon_species.csv")
    stats = _read("pokemon_stats.csv")
    pokemon_types = _read("pokemon_types.csv")
    types = _read("types.csv")
    efficacy = _read("type_efficacy.csv")

    type_names = types.set_index("id")["identifier"].str.capitalize()
    wide_stats = stats.pivot(index="pokemon_id", columns="stat_id", values="base_stat").rename(columns=STAT_COLUMNS)
    pokemon_types["type"] = pokemon_types["type_id"].map(type_names)
    wide_types = pokemon_types.pivot(index="pokemon_id", columns="slot", values="type")

    table = pokemon.merge(species[["id", "identifier", "generation_id", "is_legendary", "is_mythical"]]
                          .rename(columns={"id": "species_id", "identifier": "species"}), on="species_id")
    table = table.join(wide_stats, on="id").join(wide_types, on="id")
    table = table.dropna(subset=["hp", 1])
    result = pd.DataFrame({
        "pokemon_id": table["id"].astype(int),
        "name": table["species"].str.replace("-", " ").str.title(),
        "type_1": table[1],
        "type_2": table[2],
        **{column: table[column].astype(int) for column in STAT_COLUMNS.values()},
        "generation": table["generation_id"].astype(int),
        "is_legendary": (table["is_legendary"] | table["is_mythical"]).astype(bool),
    }).sort_values("pokemon_id").reset_index(drop=True)

    chart = pd.DataFrame({
        "attacking_type": efficacy["damage_type_id"].map(type_names),
        "defending_type": efficacy["target_type_id"].map(type_names),
        "multiplier": efficacy["damage_factor"] / 100,
    }).dropna()
    chart = chart[chart["attacking_type"].isin(result["type_1"].unique())]
    return result, chart.reset_index(drop=True)


def simulate_battles(rng: np.random.Generator, pokemon: pd.DataFrame, chart: pd.DataFrame) -> pd.DataFrame:
    """Simulate battles: stronger, faster, type-advantaged Pokémon usually win."""
    multipliers = {(row.attacking_type, row.defending_type): row.multiplier for row in chart.itertuples()}
    weights = np.where(pokemon["is_legendary"], 0.3, 1.0)
    weights = weights / weights.sum()
    first_index = rng.choice(len(pokemon), size=N_BATTLES, p=weights)
    second_index = rng.choice(len(pokemon), size=N_BATTLES, p=weights)
    same = first_index == second_index
    second_index[same] = (second_index[same] + 1) % len(pokemon)

    records = pokemon.to_dict("records")

    def effectiveness(attacker: dict, defender: dict) -> float:
        best = 0.0
        for attacking_type in (attacker["type_1"], attacker["type_2"]):
            if not isinstance(attacking_type, str):
                continue
            factor = 1.0
            for defending_type in (defender["type_1"], defender["type_2"]):
                if isinstance(defending_type, str):
                    factor *= multipliers.get((attacking_type, defending_type), 1.0)
            best = max(best, factor)
        return max(best, 0.25)

    def power(attacker: dict, defender: dict) -> float:
        offence = max(attacker["attack"], attacker["sp_attack"])
        bulk = attacker["hp"] + (attacker["defense"] + attacker["sp_defense"]) / 2
        return (0.55 * offence * effectiveness(attacker, defender) + 0.35 * bulk + 0.6 * attacker["speed"])

    rows = []
    for battle, (i, j) in enumerate(zip(first_index, second_index, strict=True), start=1):
        first, second = records[i], records[j]
        gap = (power(first, second) - power(second, first)) / 18 + 0.15
        first_wins = rng.random() < 1 / (1 + np.exp(-gap))
        winner = first if first_wins else second
        rows.append({
            "battle_id": battle,
            "first_pokemon": first["pokemon_id"],
            "second_pokemon": second["pokemon_id"],
            "winner": winner["pokemon_id"],
            "p1_hp_remaining": int(rng.integers(1, first["hp"] + 1)) if first_wins else 0,
        })
    return pd.DataFrame(rows)


def inject_defects(rng: np.random.Generator, pokemon: pd.DataFrame, battles: pd.DataFrame,
                   registry: DefectRegistry) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Inject the Beginner hidden defects and record them."""

    def record(defect_id, table, column, kind, description, rows, how, revealed="Step 6"):
        registry.record(Defect(id=defect_id, track=TRACK_ID, level="beginner", table=table, column=column,
                               kind=kind, description=description, affected_rows=rows,
                               how_to_detect=how, revealed_at=revealed))

    record("DS-B-001", "combats.csv", "p1_hp_remaining", "leakage",
           "`p1_hp_remaining` is only known after the battle: > 0 exactly when the first Pokémon wins",
           len(battles), "Accuracy ≈ 100% with it; feature importance; `(p1_hp_remaining > 0) == (winner == first)`")

    pokemon = pokemon.copy()
    pokemon["type_2"] = pokemon["type_2"].astype(object)
    missing = pokemon.index[pokemon["type_2"].isna()]
    as_text = rng.choice(missing, size=len(missing) // 3, replace=False)
    pokemon.loc[as_text, "type_2"] = rng.choice(["None", "none"], size=len(as_text))
    record("DS-B-002", "pokemon.csv", "type_2", "null",
           "Missing second type encoded three ways: empty, `None`, `none`",
           len(as_text), "`value_counts(dropna=False)` on type_2 shows `None` as a type")

    duplicated_names = int(pokemon["name"].duplicated(keep=False).sum())
    record("DS-B-003", "pokemon.csv", "name", "duplicate",
           "Natural (not injected): alternate forms (Mega, regional...) share the species name with different stats",
           duplicated_names, "`name.duplicated()`; joining battles on name instead of pokemon_id multiplies rows")

    battles = battles.copy()
    self_rows = rng.choice(battles.index, size=150, replace=False)
    battles.loc[self_rows, "second_pokemon"] = battles.loc[self_rows, "first_pokemon"]
    battles.loc[self_rows, "winner"] = battles.loc[self_rows, "first_pokemon"]
    record("DS-B-004", "combats.csv", "second_pokemon", "outlier",
           "Battles of a Pokémon against itself (first_pokemon == second_pokemon), always won by 'first'",
           len(self_rows), "`(first_pokemon == second_pokemon).sum()`")
    return pokemon, battles


def build(registry: DefectRegistry) -> dict[str, int]:
    """Build the DS Beginner raw data; returns row counts per file."""
    rng = np.random.default_rng(SEED)
    pokemon, chart = build_pokemon()
    battles = simulate_battles(rng, pokemon, chart)
    pokemon, battles = inject_defects(rng, pokemon, battles, registry)

    output = raw_data_dir(TRACK_ID)
    write_csv(pokemon, output / "pokemon.csv")
    write_csv(battles, output / "combats.csv")
    write_csv(chart, output / "type_chart.csv")
    return {"pokemon.csv": len(pokemon), "combats.csv": len(battles), "type_chart.csv": len(chart)}


if __name__ == "__main__":
    shared_registry = open_registry()
    print(build(shared_registry))
    save_registry(shared_registry)
