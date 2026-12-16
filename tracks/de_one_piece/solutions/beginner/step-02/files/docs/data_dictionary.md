# Data dictionary — raw files (`data/raw/`)

> Written from the files themselves (headers + a sample of rows). Types are what the values look like, not guarantees.

## crews.csv — one row per pirate crew (150 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| crew_id | text | Crew identifier, `C` + 3 digits | `C053` |
| crew_name | text | Crew name | `Iron Comet Pirates` |
| ship_name | text | Crew ship | `Dawn Rarizu` |
| sea_region | text | Home sea region | `Grand Line` |
| threat_level | text | Marine threat assessment: Low, Medium, High, Critical | `High` |
| founded_year | integer | Year the crew was founded | `1511` |

## characters.csv — one row per pirate (~3,000 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| character_id | text | Pirate identifier, `P` + 4 digits | `P1206` |
| name | text | Full name | `Milo Shidomi` |
| epithet | text, nullable | Nickname | `Iron Comet` |
| crew_id | text, nullable | Crew (→ crews.crew_id) | `C109` |
| role | text | captain, fighter, navigator, doctor, cook, sniper, archaeologist, shipwright, musician, helmsman | `sniper` |
| sea_region | text | Region where the pirate was last seen | `Grand Line` |
| devil_fruit | text, nullable | Devil fruit eaten | `Kumo-Kumo Fruit` |
| devil_fruit_type | text, nullable | Paramecia, Zoan, Logia | `Zoan` |
| haki | text, nullable | Haki mastered (observation, armament, conqueror, combinations with `+`) | `observation+armament` |
| current_bounty | integer | Current bounty in Berries | `374900000` |
| status | text | active, captured, deceased | `captured` |
| first_seen_date | date | First Marine record | `2019-04-04` |

## bounty_history.csv — one row per bounty update (~13,000 rows)
| Column | Type | Description | Example |
|---|---|---|---|
| history_id | text | Update identifier, `H` + 5 digits | `H00047` |
| character_id | text | Pirate (→ characters.character_id) | `P0011` |
| bounty | integer | New bounty amount in Berries | `30900000` |
| effective_date | date | Date the new bounty was issued | `2013-01-12` |
| reason | text | Why the bounty changed | `raid on a port` |

## Relations
```
crews (crew_id) ──< characters (crew_id)
characters (character_id) ──< bounty_history (character_id)
```

## Open questions
- Is `current_bounty` always the latest `bounty_history` value?
