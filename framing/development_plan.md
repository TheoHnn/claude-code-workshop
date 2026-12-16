# Plan de développement — Workshop Claude Code v2

> Document de travail, à retravailler librement. Basé sur [workshop_plan.md](workshop_plan.md).
> Ordre de construction décidé : **par niveau** (socle → Débutant ×3 → Intermédiaire ×3 → Confirmé ×3 → animateur → tests).
> Légende : 🔒 décidé · ✏️ proposition · ❓ question ouverte

---

## Phase 0 — Socle technique (commun aux 3 parcours)

| # | Livrable | Contenu | Vérification |
|---|---|---|---|
| 0.1 | ✅ `pyproject.toml` + `uv.lock` | Remplace `requirements.txt`. Groupes de dépendances : `de` (dbt-duckdb), `ds` (scikit-learn, streamlit), `da` (duckdb, plotly, jinja2), `dev` (pytest, ruff), `mcp` (SDK MCP officiel) | `uv sync --group de` OK sur Windows |
| 0.2 | ✅ `workshop.py doctor` (au lieu de `setup/check_env.py`) | Vérifie Python 3.12, uv, git (Git for Windows), identité git, `claude` installé, dossier de travail, accès réseau **via uv** (détecte le besoin de `--system-certs`) | Lancé sur le poste de Théo |
| 0.3 | ✅ `workshop.py` (CLI multi-OS, stdlib seule) | `doctor`, `tracks`, `start --track --level`, `status`, `check`, `skip --step N`, `reset`. `hint` abandonné : les indices sont dans les étapes. `start` relance `uv sync` avec `--system-certs` automatiquement si besoin | 21 tests pytest |
| 0.4 | ✅ Framework de checks | Helpers réutilisables : fichier présent et non trivial, CLAUDE.md « réel » (≠ sortie brute de `/init`), docs présents, N commits conventionnels, commande qui réussit, hook actif, `.env` refusé… | Tests pytest |
| 0.5 | 🟡 Format des étapes (`authoring/STEP_FORMAT.md` + exemple réel : étape B1) | Gabarit Markdown commun (objective, concept, guiding questions, prompt tip, hints `<details>`, done when, going further) + gabarit de corrigé (prompts + code + why) | Relu par Théo |
| 0.6 | 🟡 Pipeline de données (boîte à outils commune faite : `authoring/defects.py` ; scripts par parcours en Phase 1.1) | Par parcours : `build_data.py` = téléchargement / génération des sources réelles → injection des défauts (seed fixe, reproductible) → registre des défauts généré (`facilitator/defects_registry.md`, historisé) | Deux exécutions = mêmes données |
| 0.7 | ✅ Squelette animateur | `facilitator/` : guide, timing, FAQ (vides, remplis au fil des phases) | — |

## Phase 1 — Niveau Débutant (×3 parcours)

Pour **chaque parcours** (DE One Piece, DS Pokémon, DA Marvel) :

| # | Livrable | Détail |
|---|---|---|
| 1.1 | ✅ Données (14 défauts au registre) | DE : données One Piece générées (personnages, équipages, historique des primes, signalements). DS : PokéAPI (stats, types) + combats simulés de façon déterministe. DA : FiveThirtyEight comic-characters (CC BY 4.0) + box-office MCU (sources publiques). Défauts Débutant injectés |
| 1.2 | ✅ Starter | Projet partiel réaliste : données, code de départ incomplet, **pas** de CLAUDE.md, `docs/` vide, pas de `.claude/` |
| 1.3 | ✅ Étapes B1–B7 | En anglais, selon le format 0.5 |
| 1.4 | ✅ Indices + corrigés | 2 indices par étape + corrigé (prompts, code, pourquoi ça marche). État corrigé utilisable par `workshop.py skip` |
| 1.5 | ✅ Checks | Definition of Done Débutant automatisée là où c'est possible |
| 1.6 | 🟡 Test | Bout en bout automatisé ✅ (via `skip`, 3/3 parcours verts). Reste : test réel par Théo en participant, puis avec **Sonnet** |

**Jalon Phase 1** : les 3 niveaux Débutant sont jouables de bout en bout. ⏸️ Revue avec Théo avant la Phase 2.

## Phase 2 — Niveau Intermédiaire (×3)

- Starter = état corrigé du Débutant (CLAUDE.md, docs, silver / baseline / première page).
- Étapes I1–I7 : settings et permissions, skill, hooks, subagent, **prompt injection** injectée dans les données, feature complète, docs.
- Défauts supplémentaires + injection de prompt ajoutés au pipeline de données et au registre.
- Corrigés : exemples de skills, hooks et agents par parcours.
- Checks et test Sonnet.

**Jalon Phase 2** : revue avec Théo.

## Phase 3 — Niveau Confirmé (×3)

| # | Livrable | Détail |
|---|---|---|
| 3.1 | Serveur MCP de tickets (commun) | `mcp/ticket_tracker/` : SDK MCP Python officiel, transport stdio, stockage SQLite. **Tools** : `list_tickets`, `get_ticket`, `create_ticket`, `update_status`, `add_comment`, `assign`. **Resources** : `tickets://board`, `tickets://{id}`. Branché via `claude mcp add` / `.mcp.json`, avec approbation du serveur → montre le vrai fonctionnement d'un MCP |
| 3.2 | Backlog par parcours | 4 à 6 tickets réalistes par parcours (DE : ingestion JSON des signalements, snapshots de primes… DS : réentraînement, modèle v2… DA : demandes de parties prenantes) |
| 3.3 | Starter | Projet « réaliste » : harnais de base, historique git, backlog chargé |
| 3.4 | Étapes A1–A6 | MCP, du ticket à la livraison, headless (`claude -p`), plugin + marketplace locale, harnais personnel, **parallélisme en dernier** |
| 3.5 | Corrigés, checks, test Sonnet | — |

**Jalon Phase 3** : revue avec Théo.

## Phase 4 — Supports animateur & participants

- Slides PowerPoint du socle (10 min) — voir ❓ D3.
- Fiche mémo d'une page (commandes, raccourcis, bons réflexes, sécurité).
- Guide animateur : timing minute par minute, défauts cachés et moment de la révélation, FAQ des blocages, plan B en cas de souci réseau ou licence.
- README participant : installation en 3 commandes, choix du parcours et du niveau.

## Phase 5 — Session test & ajustements

- Session test en local (date à définir).
- Comparaison Opus / Sonnet consignée dans `docs/`.
- Ajustements des étapes, indices et timing.

---

## Décisions 🔒

| # | Question | Décision |
|---|---|---|
| D1 | **Où vit le dossier de travail du participant ?** | **Hors du repo** : `~/claude-workshop/<parcours>-<niveau>/`, créé et affiché par `workshop.py start`. Claude ne voit que le projet, pas les corrigés |
| D2 | **Étapes communes (B1–B4)** | **Gabarit commun + variantes par parcours**, assemblés par un script en un fichier par étape |
| D3 | **Slides PowerPoint** | **J'écris, je génère et je fais la mise en forme**, avec le thème (couleurs, polices, mises en page) repris du PowerPoint eXalt Value de Théo. Seul le thème est réutilisé, jamais le contenu (document personnel) |
| D4 | **Volume de données** | DE ~5–20 k lignes · DS ~800 Pokémon / 50 k combats · DA ~16 k personnages, exécution < 10 s |
