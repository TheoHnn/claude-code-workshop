# Data dictionary — raw files (`data/raw/`)

> Written from the files themselves (headers + samples). Pokémon stats come from PokéAPI (BSD-3-Clause).

## pokemon.csv — one row per Pokémon form (~1,350 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| pokemon_id | integer | Unique id (alternate forms have ids > 10000) | `6` |
| name | text | Species name (alternate forms share it ⚠️) | `Charizard` |
| type_1 | text | Primary type | `Fire` |
| type_2 | text, nullable | Secondary type | `Flying` |
| hp, attack, defense, sp_attack, sp_defense, speed | integer | Base stats | `78, 84, 78, 109, 85, 100` |
| generation | integer | Game generation (1–9) | `1` |
| is_legendary | boolean | Legendary or mythical | `False` |

## combats.csv — one row per battle (50,000 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| battle_id | integer | Battle identifier | `1` |
| first_pokemon | integer | Pokémon that attacks first (→ pokemon_id) | `6` |
| second_pokemon | integer | Opponent (→ pokemon_id) | `9` |
| winner | integer | Winner's pokemon_id — **target** | `9` |
| p1_hp_remaining | integer | HP left to the first Pokémon at the end of the battle | `0` |

## type_chart.csv — damage multipliers (324 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| attacking_type | text | Type of the attack | `Water` |
| defending_type | text | Type of the defender | `Fire` |
| multiplier | float | 0, 0.5, 1 or 2 | `2.0` |

## Target
`first_wins = winner == first_pokemon` (binary, ~51% positive).

## Open questions
- Battle dates are not provided: no time-based split possible.
- How is a missing `type_2` encoded?
