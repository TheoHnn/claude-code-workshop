"""Train the battle outcome model."""

from data import load_combats, load_pokemon


def build_features(combats, pokemon):
    # TODO
    raise NotImplementedError


def main():
    combats = load_combats()
    pokemon = load_pokemon()
    print(f"{len(combats)} battles, {len(pokemon)} pokemon")
    # TODO: features, model, evaluation


if __name__ == "__main__":
    main()
