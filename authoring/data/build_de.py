"""DE track — One Piece "Marine Intelligence Pipeline" data (synthetic).

No public One Piece dataset exists with this granularity, so data is generated
with a fixed seed: crews, characters (pirates), bounty history. Names are
procedurally generated (no canon characters). Hidden defects are injected
afterwards and recorded in the facilitator registry.
"""

from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd

from authoring.data.common import open_registry, raw_data_dir, save_registry, write_csv
from authoring.defects import (
    Defect,
    DefectRegistry,
    inject_duplicates,
    inject_format_variants,
    inject_orphans,
    inject_value_variants,
)

TRACK_ID = "de_one_piece"
SEED = 1522
N_CREWS = 150
N_CHARACTERS = 3000

SEA_REGIONS = ["East Blue", "West Blue", "North Blue", "South Blue", "Grand Line", "New World"]
REGION_WEIGHTS = [0.12, 0.10, 0.10, 0.10, 0.30, 0.28]
THREAT_LEVELS = ["Low", "Medium", "High", "Critical"]
ROLES = ["fighter", "navigator", "doctor", "cook", "sniper", "archaeologist", "shipwright",
         "musician", "helmsman"]
FRUIT_TYPES = ["Paramecia", "Zoan", "Logia"]
FRUIT_TYPE_WEIGHTS = [0.65, 0.27, 0.08]
HAKI = ["observation", "armament", "conqueror", "observation+armament",
        "armament+conqueror", "observation+armament+conqueror"]
STATUSES = ["active", "captured", "deceased"]

SYLLABLES = ["ba", "ko", "ra", "zu", "mi", "te", "lo", "ka", "shi", "do", "ge", "ro", "fu", "na",
             "yo", "ha", "ji", "mo", "sa", "ri", "gan", "dor", "vel", "tor", "kai", "ren"]
EPITHET_ADJECTIVES = ["Iron", "Red", "Silent", "Mad", "Golden", "Black", "Storm", "Salt", "Grinning",
                      "Thousand-Blade", "Ghost", "Copper", "Howling", "Crimson", "Frozen"]
EPITHET_NOUNS = ["Fist", "Tide", "Shark", "Wolf", "Gale", "Anchor", "Viper", "Cannon", "Lantern",
                 "Hook", "Kraken", "Comet", "Reef", "Harpoon", "Thunder"]
FRUIT_WORDS = ["Tetsu", "Kaze", "Hoshi", "Kumo", "Neji", "Oto", "Hari", "Kusa", "Same", "Tako",
               "Yuki", "Hai", "Nami", "Sabi", "Kane", "Fuku", "Ito", "Zuno", "Rui", "Kiba"]
SHIP_WORDS = ["Dawn", "Serpent", "Marauder", "Lucky", "Wraith", "Squall", "Gull", "Breaker"]


def _name(rng: np.random.Generator, min_syllables: int = 2, max_syllables: int = 3) -> str:
    count = int(rng.integers(min_syllables, max_syllables + 1))
    return "".join(rng.choice(SYLLABLES, size=count)).capitalize()


def _epithet(rng: np.random.Generator) -> str:
    return f"{rng.choice(EPITHET_ADJECTIVES)} {rng.choice(EPITHET_NOUNS)}"


def build_crews(rng: np.random.Generator) -> pd.DataFrame:
    """Generate crews with a region and a threat level."""
    rows = []
    used_names: set[str] = set()
    for index in range(1, N_CREWS + 1):
        name = f"{_epithet(rng)} Pirates"
        while name in used_names:
            name = f"{_epithet(rng)} Pirates"
        used_names.add(name)
        region = rng.choice(SEA_REGIONS, p=REGION_WEIGHTS)
        threat_weights = [0.05, 0.25, 0.40, 0.30] if region in ("Grand Line", "New World") \
            else [0.45, 0.40, 0.13, 0.02]
        rows.append({
            "crew_id": f"C{index:03d}",
            "crew_name": name,
            "ship_name": f"{rng.choice(SHIP_WORDS)} {_name(rng, 2, 2)}",
            "sea_region": region,
            "threat_level": rng.choice(THREAT_LEVELS, p=threat_weights),
            "founded_year": int(rng.integers(1495, 1523)),
        })
    return pd.DataFrame(rows)


def build_characters_and_history(
    rng: np.random.Generator, crews: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate pirates and their bounty history (current bounty = last history value)."""
    threat_scale = {"Low": 8e6, "Medium": 4e7, "High": 1.5e8, "Critical": 6e8}
    crew_ids = crews["crew_id"].to_numpy()
    characters, history = [], []
    captains_assigned: set[str] = set()
    history_id = 1
    for index in range(1, N_CHARACTERS + 1):
        crew = crews.iloc[int(rng.integers(0, len(crews)))]
        is_captain = crew["crew_id"] not in captains_assigned and rng.random() < 0.08
        if is_captain:
            captains_assigned.add(crew["crew_id"])
        role = "captain" if is_captain else str(rng.choice(ROLES))
        has_fruit = rng.random() < (0.45 if is_captain else 0.18)
        fruit_word = rng.choice(FRUIT_WORDS)
        haki = rng.choice(HAKI) if rng.random() < (0.6 if is_captain else 0.15) else None
        region = crew["sea_region"] if rng.random() < 0.8 else rng.choice(SEA_REGIONS, p=REGION_WEIGHTS)
        scale = threat_scale[crew["threat_level"]] * (3.5 if is_captain else 1.0)
        scale *= 1.8 if has_fruit else 1.0
        scale *= 1.6 if haki else 1.0
        final_bounty = int(round(float(rng.lognormal(np.log(scale), 0.8)), -5)) or 100_000
        first_seen = date(2012, 1, 1) + timedelta(days=int(rng.integers(0, 3650)))

        n_updates = int(rng.integers(1, 9))
        fractions = np.sort(rng.uniform(0.05, 1.0, size=n_updates))
        fractions[-1] = 1.0
        update_date = first_seen
        for update, fraction in enumerate(fractions):
            update_date = update_date + timedelta(days=int(rng.integers(30, 400)))
            if update_date > date(2026, 6, 30):
                update_date = date(2026, 6, 30) - timedelta(days=int(rng.integers(0, 60)))
            history.append({
                "history_id": f"H{history_id:05d}",
                "character_id": f"P{index:04d}",
                "bounty": max(100_000, int(round(final_bounty * fraction, -5))),
                "effective_date": update_date.isoformat(),
                "reason": "first bounty" if update == 0 else str(rng.choice(
                    ["battle against the Marines", "attack on a government ship", "escape from prison",
                     "alliance with a dangerous crew", "defeat of a rival captain", "raid on a port"])),
            })
            history_id += 1
        current_bounty = history[-1]["bounty"]

        characters.append({
            "character_id": f"P{index:04d}",
            "name": f"{_name(rng)} {_name(rng)}",
            "epithet": _epithet(rng) if rng.random() < 0.4 else None,
            "crew_id": crew["crew_id"] if rng.random() > 0.03 else None,
            "role": role,
            "sea_region": region,
            "devil_fruit": f"{fruit_word}-{fruit_word} Fruit" if has_fruit else None,
            "devil_fruit_type": rng.choice(FRUIT_TYPES, p=FRUIT_TYPE_WEIGHTS) if has_fruit else None,
            "haki": haki,
            "current_bounty": current_bounty,
            "status": rng.choice(STATUSES, p=[0.8, 0.12, 0.08]),
            "first_seen_date": first_seen.isoformat(),
        })
    assert set(crew_ids) >= {row["crew_id"] for row in characters if row["crew_id"]}
    return pd.DataFrame(characters), pd.DataFrame(history)


def _bounty_formatter(rng: np.random.Generator):
    def format_bounty(value: object) -> str:
        amount = int(value)
        style = int(rng.integers(0, 3))
        if style == 0:
            return f"{amount:,}"
        if amount >= 1_000_000_000:
            return f"{amount / 1e9:.2f}B"
        return f"{amount / 1e6:.1f}M"
    return format_bounty


def _future_date(rng: np.random.Generator):
    def format_date(_value: object) -> str:
        return (date(2027, 3, 1) + timedelta(days=int(rng.integers(0, 1200)))).isoformat()
    return format_date


def inject_defects(
    rng: np.random.Generator,
    characters: pd.DataFrame,
    history: pd.DataFrame,
    registry: DefectRegistry,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Inject the Beginner hidden defects and record them."""

    def record(defect_id, table, column, kind, description, rows, how, revealed="Step 6"):
        registry.record(Defect(id=defect_id, track=TRACK_ID, level="beginner", table=table, column=column,
                               kind=kind, description=description, affected_rows=rows,
                               how_to_detect=how, revealed_at=revealed))

    history, count = inject_format_variants(history, "bounty", rng, 0.04, _bounty_formatter(rng))
    record("DE-B-001", "bounty_history.csv", "bounty", "format",
           "Bounties stored as text in mixed formats: `1,500,000`, `300.0M`, `1.25B`",
           count, "`TRY_CAST(bounty AS BIGINT)` silently returns NULL for these rows; count NULLs after cast")

    def vary_name(rows: pd.DataFrame) -> pd.DataFrame:
        rows = rows.copy()
        rows["name"] = [name.upper() if position % 2 else f" {name} " for position, name in
                        enumerate(rows["name"])]
        return rows

    characters, count = inject_duplicates(characters, rng, 0.015, vary_name)
    record("DE-B-002", "characters.csv", "character_id", "duplicate",
           "Same character twice (same id), name in a different casing or with spaces",
           count, "dbt `unique` test on character_id; `COUNT(*)` vs `COUNT(DISTINCT character_id)`")

    characters, count = inject_orphans(characters, "crew_id", rng, 0.01, ["C999", "C404", "C000"])
    record("DE-B-003", "characters.csv", "crew_id", "orphan",
           "crew_id pointing to crews that do not exist (C999, C404, C000)",
           count, "dbt `relationships` test to crews; LEFT JOIN crews WHERE crew_name IS NULL")

    variants = {
        "Grand Line": ["Grand line", "GRAND LINE", "Grand Line "],
        "New World": ["New Wolrd", "new world"],
        "East Blue": ["East blue", "Eastblue"],
        "West Blue": ["West blue"],
        "North Blue": ["North blue", "Nort Blue"],
        "South Blue": ["South blue"],
    }
    characters, count = inject_value_variants(characters, "sea_region", rng, 0.03, variants)
    record("DE-B-004", "characters.csv", "sea_region", "typo",
           "Sea region spelled inconsistently (`Grand line`, `New Wolrd`, trailing space...)",
           count, "`SELECT sea_region, COUNT(*) ... GROUP BY 1` shows >6 values; `accepted_values` test")

    history, count = inject_format_variants(history, "effective_date", rng, 0.005, _future_date(rng))
    record("DE-B-005", "bounty_history.csv", "effective_date", "outlier",
           "Bounty updates dated in the future (2027–2030)",
           count, "`MAX(effective_date)` > today; current bounty no longer equals the latest dated update")
    return characters, history


def build(registry: DefectRegistry) -> dict[str, int]:
    """Build the DE Beginner raw data; returns row counts per file."""
    rng = np.random.default_rng(SEED)
    crews = build_crews(rng)
    characters, history = build_characters_and_history(rng, crews)
    characters, history = inject_defects(rng, characters, history, registry)

    output = raw_data_dir(TRACK_ID)
    write_csv(crews, output / "crews.csv")
    write_csv(characters, output / "characters.csv")
    write_csv(history, output / "bounty_history.csv")
    return {"crews.csv": len(crews), "characters.csv": len(characters), "bounty_history.csv": len(history)}


if __name__ == "__main__":
    shared_registry = open_registry()
    print(build(shared_registry))
    save_registry(shared_registry)
