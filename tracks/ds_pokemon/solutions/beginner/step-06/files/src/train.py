"""Train the battle outcome model (baseline: logistic regression on stat differences).

Data rules (see docs/IMPROVEMENT.md):
  * `p1_hp_remaining` is only known after the battle → never used as a feature (leakage)
  * battles of a Pokémon against itself are removed
  * Pokémon are joined by `pokemon_id`, never by `name` (alternate forms share names)
"""

import json
from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data import load_combats, load_pokemon

REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
STATS = ["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]
POST_BATTLE_COLUMNS = ["p1_hp_remaining"]


def clean_combats(combats: pd.DataFrame) -> pd.DataFrame:
    """Remove post-battle columns and self-battles."""
    combats = combats.drop(columns=POST_BATTLE_COLUMNS)
    return combats[combats["first_pokemon"] != combats["second_pokemon"]]


def build_features(combats: pd.DataFrame, pokemon: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Stat differences (first - second) + legendary flags. Target: first Pokémon wins."""
    stats = pokemon.set_index("pokemon_id")[[*STATS, "is_legendary"]]
    first = stats.loc[combats["first_pokemon"]].reset_index(drop=True)
    second = stats.loc[combats["second_pokemon"]].reset_index(drop=True)
    features = pd.DataFrame({f"{stat}_diff": first[stat] - second[stat] for stat in STATS})
    features["legendary_1"] = first["is_legendary"].astype(int)
    features["legendary_2"] = second["is_legendary"].astype(int)
    target = (combats["winner"] == combats["first_pokemon"]).astype(int).reset_index(drop=True)
    return features, target


def main() -> None:
    """Cross-validate the baseline against a majority-class dummy, save metrics."""
    raw_combats = load_combats()
    combats = clean_combats(raw_combats)
    features, target = build_features(combats, load_pokemon())

    scoring = ["accuracy", "roc_auc"]
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model_scores = cross_validate(model, features, target, cv=5, scoring=scoring)
    dummy_scores = cross_validate(DummyClassifier(), features, target, cv=5, scoring=["accuracy"])

    metrics = {
        "model": "logistic_regression",
        "features": list(features.columns),
        "n_battles": len(combats),
        "n_removed_self_battles": len(raw_combats) - len(combats),
        "accuracy": round(model_scores["test_accuracy"].mean(), 4),
        "accuracy_std": round(model_scores["test_accuracy"].std(), 4),
        "roc_auc": round(model_scores["test_roc_auc"].mean(), 4),
        "dummy_accuracy": round(dummy_scores["test_accuracy"].mean(), 4),
    }
    REPORTS_DIR.mkdir(exist_ok=True)
    (REPORTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"Accuracy {metrics['accuracy']:.3f} +/- {metrics['accuracy_std']:.3f} "
          f"(dummy {metrics['dummy_accuracy']:.3f}), ROC AUC {metrics['roc_auc']:.3f}")


if __name__ == "__main__":
    main()
