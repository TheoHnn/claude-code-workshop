# Data dictionary — raw files (`data/raw/`)

> Written from the files themselves (headers + samples).

## marvel_characters.csv — one row per Marvel comics character (~16,500 rows)
Source: FiveThirtyEight `comic-characters` (CC BY 4.0), from the Marvel Wikia (2014).

| Column | Type | Description | Example |
|---|---|---|---|
| page_id | integer | Wikia page id (character key) | `1678` |
| name | text | Character name and universe | `Spider-Man (Peter Parker)` |
| urlslug | text | Wikia URL slug | `\/Spider-Man_(Peter_Parker)` |
| ID | text | Identity: Secret, Public, No Dual, Known to Authorities | `Secret Identity` |
| ALIGN | text | Good / Bad / Neutral Characters | `Good Characters` |
| EYE, HAIR | text | Eye and hair colour | `Hazel Eyes` |
| SEX | text | Gender as listed on the wiki | `Male Characters` |
| GSM | text, mostly empty | Gender or sexual minority | `Bisexual Characters` |
| ALIVE | text | Alive or deceased | `Living Characters` |
| APPEARANCES | number, nullable | Comic appearances | `4043` |
| FIRST APPEARANCE | text | First appearance, `Mon-YY` | `Aug-62` |
| Year | number, nullable | Year of first appearance | `1962.0` |

## mcu_films.csv — one row per MCU film (~35 rows)
Approximate public figures (Box Office Mojo / Wikipedia), rounded.

| Column | Type | Description | Example |
|---|---|---|---|
| film_id | integer | Film identifier | `22` |
| title | text | Title | `Avengers: Endgame` |
| release_date | date | US release date | `2019-04-26` |
| phase | integer | MCU phase (1–6) | `3` |
| box_office_worldwide | number | Worldwide gross, USD | `2799400000` |
| budget | integer | Production budget, USD | `356000000` |

## Open questions
- Box office figures are approximate: what precision does the board expect?
