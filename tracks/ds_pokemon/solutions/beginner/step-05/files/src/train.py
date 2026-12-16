"""Train the battle outcome model (baseline: logistic regression)."""

import json
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data import load_combats, load_pokemon

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
STATS = ["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]


def build_features(combats: pd.DataFrame, pokemon: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """One row per battle: battle columns + stats of both Pokémon. Target: first Pokémon wins."""
    stats = pokemon[["pokemon_id", *STATS]]
    battles = combats.merge(stats.add_suffix("_1"), left_on="first_pokemon", right_on="pokemon_id_1")
    battles = battles.merge(stats.add_suffix("_2"), left_on="second_pokemon", right_on="pokemon_id_2")
    target = (battles["winner"] == battles["first_pokemon"]).astype(int)
    features = battles.drop(columns=["battle_id", "winner", "first_pokemon", "second_pokemon",
                                     "pokemon_id_1", "pokemon_id_2"])
    for stat in STATS:
        features[f"{stat}_diff"] = features[f"{stat}_1"] - features[f"{stat}_2"]
    return features, target


def main() -> None:
    """Train, evaluate on a hold-out set, save metrics."""
    features, target = build_features(load_combats(), load_pokemon())
    x_train, x_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(x_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(x_test))

    REPORTS_DIR.mkdir(exist_ok=True)
    metrics = {"model": "logistic_regression", "accuracy": round(accuracy, 4), "n_features": features.shape[1]}
    (REPORTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"Accuracy: {accuracy:.3f} on {len(x_test)} test battles")


if __name__ == "__main__":
    main()
