# Claude Code Workshop for Data Teams

Learn Claude Code hands-on, on a data project that looks like yours.

| Track | Theme | You build | Stack |
|---|---|---|---|
| `de` — Data Engineer | One Piece — *Marine Intelligence Pipeline* | A tested dbt pipeline | Python, dbt, DuckDB |
| `ds` — Data Scientist | Pokémon — *Battle Predictor* | An evaluated model | Python, pandas, scikit-learn |
| `da` — Data Analyst | Marvel — *MCU Report* | An HTML report for executives | Python, DuckDB SQL, Plotly |

Each track has 3 independent levels: **beginner** (available), intermediate and advanced (coming soon).

## 1. Install (once)

> 👉 **First time? Follow the illustrated [step-by-step setup guide](SETUP.md)** (Windows & macOS). The summary below is for people who are comfortable with a terminal.

You need **git**, **[uv](https://docs.astral.sh/uv/getting-started/installation/)** and **[Claude Code](https://docs.claude.com/en/docs/claude-code/setup)** (logged in). On Windows, git must be [Git for Windows](https://git-scm.com/downloads/win).

⚠️ Clone into a normal local folder (e.g. `~/dev`), **not** into OneDrive, Dropbox, Proton Drive or iCloud: sync tools rename files inside `.git` and break the repository.

```bash
git clone <this repo URL>
cd claude-code-workshop
uv run workshop.py doctor        # checks everything; follow the hints if something is red
```

## 2. Start your track

```bash
uv run workshop.py tracks                                  # list tracks and levels
uv run workshop.py start --track de --level beginner       # or ds / da
```

This creates your project in `~/claude-workshop/<track>-<level>/` (outside this repo), with its own git repository and dependencies. Then:

```bash
cd ~/claude-workshop/de_one_piece-beginner                 # path printed by `start`
claude
```

## 3. Follow the steps

Open the steps **in this repo** (your IDE or GitHub), one at a time:

```
tracks/<track>/steps/beginner/01-first-contact.md
tracks/<track>/steps/beginner/02-prompting.md
...
```

Each step gives an **objective**, not a recipe. Your answers will differ from your neighbour's — that's the point. When stuck: open the hints, then the solution.

## 4. Useful commands (run them from this repo)

| Command | What it does |
|---|---|
| `uv run workshop.py status` | Your track, level, workspace and steps |
| `uv run workshop.py skip --step 3` | Catch up: apply the solution of steps 1–3 (commit your work first) |
| `uv run workshop.py check` | Check the level's Definition of Done |
| `uv run workshop.py reset` | Start the level over (your workspace is deleted) |

Behind a corporate proxy? `start` handles it automatically; for manual `uv` commands add `--system-certs`.

## Data & licences
- Pokémon stats and types: [PokéAPI](https://github.com/PokeAPI/pokeapi) (BSD-3-Clause); battles are simulated.
- Marvel characters: [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/comic-characters) (CC BY 4.0); MCU box office: approximate public figures.
- One Piece data: entirely synthetic.

The datasets are for training purposes only.

---
Authors: see [CLAUDE.md](CLAUDE.md), [framing/](framing/) and [docs/](docs/).
