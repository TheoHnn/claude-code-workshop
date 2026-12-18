"""Exploratory data analysis: saves figures to reports/figures/."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from data import load_combats, load_pokemon  # noqa: E402

FIGURES_DIR = Path(__file__).resolve().parent.parent / "reports" / "figures"
STATS = ["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]


def plot_stat_distributions(pokemon) -> Path:
    """Histogram of each base stat."""
    figure, axes = plt.subplots(2, 3, figsize=(12, 6))
    for axis, stat in zip(axes.flat, STATS, strict=True):
        axis.hist(pokemon[stat], bins=30, color="#3b6ea5")
        axis.set_title(stat)
    figure.suptitle("Base stat distributions")
    figure.tight_layout()
    path = FIGURES_DIR / "stat_distributions.png"
    figure.savefig(path, dpi=100)
    plt.close(figure)
    return path


def plot_win_rate_by_speed(combats, pokemon) -> Path:
    """Share of battles won by the first Pokémon, by speed difference bucket."""
    speeds = pokemon.set_index("pokemon_id")["speed"]
    speed_diff = combats["first_pokemon"].map(speeds) - combats["second_pokemon"].map(speeds)
    first_wins = combats["winner"] == combats["first_pokemon"]
    buckets = (speed_diff // 20 * 20).clip(-100, 100)
    win_rate = first_wins.groupby(buckets).mean()
    figure, axis = plt.subplots(figsize=(8, 4))
    axis.bar(win_rate.index, win_rate.values, width=15, color="#d1495b")
    axis.set_xlabel("speed(first) - speed(second)")
    axis.set_ylabel("first Pokémon win rate")
    axis.set_title("Faster Pokémon win more often")
    figure.tight_layout()
    path = FIGURES_DIR / "win_rate_by_speed.png"
    figure.savefig(path, dpi=100)
    plt.close(figure)
    return path


def main() -> None:
    """Print a data summary and save the figures."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    pokemon, combats = load_pokemon(), load_combats()
    print(pokemon.describe().round(1))
    print(f"\n{len(combats)} battles, first pokemon wins {(combats['winner'] == combats['first_pokemon']).mean():.1%}")
    for path in (plot_stat_distributions(pokemon), plot_win_rate_by_speed(combats, pokemon)):
        print(f"saved {path.name}")


if __name__ == "__main__":
    main()
