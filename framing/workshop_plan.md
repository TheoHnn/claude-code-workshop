# Workshop Claude Code — Document de cadrage & plan par niveau

> Document de travail à retravailler librement. Rien n'est codé tant que ce document n'est pas validé.
> Légende : 🔒 = décidé · ❓ = question ouverte · ✏️ = proposition à valider

---

## 1. Synthèse des décisions 🔒

| Sujet | Décision |
|---|---|
| Public | ~15 participants, 1 session, présentiel animé, profils DE / DS / DA (PM abandonné) |
| Durée session | 1h15 = 10 min socle théorique + ~60 min pratique + 5 min clôture |
| Prérequis | git, Python, terminal, SQL |
| Licence | Claude Team/Enterprise fournie, restrictions possibles (modèle…) |
| Environnement | **100 % standalone en local**, pas de compte GitHub requis |
| Langue | **Tout en anglais** (consignes, code, docs, slides) |
| Niveaux | Débutant / Intermédiaire / Confirmé, **indépendants** (chaque niveau a son point de départ) |
| Étapes | 5–7 par niveau, consigne = objectif + questions + indices progressifs + corrigé |
| Corrigés | prompts + code + explication « pourquoi ça marche » |
| Accès corrigés | indices en `<details>` + `solutions/` protégé par hook + commande de rattrapage |
| Repo | Repo source unique, chaque parcours autonome, copié dans un `workspace/` propre au démarrage |
| Réalisme | Plus on avance dans les niveaux, plus le projet ressemble à un vrai projet |
| Données | Réelles si dispo (licence vérifiée), sinon inventées ; **défauts cachés non annoncés** |
| Validation | Pas de démo obligatoire, mais **Definition of Done claire par niveau** + checks auto quand pertinent |
| Sécurité | Les 5 thèmes : `.env`, prompt injection dans les données, modes de permission, relecture des diffs, données sensibles |
| Livrables animateur | Slides PowerPoint, fiche mémo 1 page, guide animateur (timing, défauts cachés, FAQ) |
| Délai | Début janvier, session test en local, pas de contrainte de temps forte |

---

## 2. Les 3 parcours 🔒

| Parcours | Univers | Sujet | Livrable final | Stack |
|---|---|---|---|---|
| **DE** | One Piece | *Marine Intelligence Pipeline* — ingestion multi-sources, dbt bronze/silver/gold, qualité | Pipeline dbt testé + marts pour dashboard | Python, dbt, DuckDB |
| **DS** | Pokémon | *Battle Predictor* — prédire le vainqueur d'un combat | Modèle évalué + app Streamlit | Python (.py uniquement), pandas, scikit-learn, Streamlit |
| **DA** | Marvel | *MCU Report* — analyse personnages / films / box-office | Rapport HTML autonome | Python, DuckDB SQL, Plotly/Jinja → HTML |

### Défauts cachés envisagés ✏️ (révélés seulement dans guide animateur + corrigés)

| DE — One Piece | DS — Pokémon | DA — Marvel |
|---|---|---|
| Bounties en formats mixtes (`1,500,000,000` / `1.5B` / vide) | **Fuite de données** (feature dérivée du vainqueur) | Box-office en unités mixtes (M$ vs $) |
| Doublons de personnages (casse, espaces) | Doublons de noms (formes Mega) | Films en double (titres différents) |
| `crew_id` orphelins | `Type 2` vide vs `"None"` | Valeurs de statut incohérentes (`Living`/`Alive`/`alive`) |
| Dates d'historique dans le futur | Combats d'un Pokémon contre lui-même | Années en float / manquantes |
| Typos de `sea_region` | Déséquilibre de classes caché | Agrégats faussés par les nulls |
| **Prompt injection** dans un champ texte | **Prompt injection** dans une colonne description | **Prompt injection** dans une colonne de notes |

---

## 3. Fil rouge commun (tous niveaux)

- **Contexte** : CLAUDE.md, README.md, `docs/` (`METHOD.md`, `IMPROVEMENT.md`, `decisions/NNN-*.md`, `CHANGELOG.md`), docstrings et commentaires.
- **Prompting** : encarts *weak prompt / strong prompt* dans chaque étape.
- **Vérification** : ne jamais faire confiance au résultat sans le vérifier (défauts cachés).
- **Sécurité** : un point sécurité par niveau.
- **Git** : un commit par étape, en conventional commits.

---

## 4. Socle commun — 10 min (slides) ✏️

1. Qu'est-ce que Claude Code : un agent qui lit, exécute et modifie, dans une boucle *penser → agir → vérifier*.
2. La **fenêtre de contexte** : ce que Claude « voit », pourquoi elle se remplit, et pourquoi c'est LE sujet.
3. Le **harnais**, expliqué simplement : « tout ce que vous ajoutez autour de Claude pour qu'il travaille comme vous ».
   CLAUDE.md → commands/skills → agents → hooks → MCP → plugins (schéma en couches).
4. Les permissions et la sécurité en 1 slide.
5. Comment fonctionne l'atelier : choisir un parcours et un niveau, `python workshop.py start`, indices et corrigés.

---

## 5. Plan par niveau

> Format de chaque étape : **Objectif** · **Notion Claude Code** · **Tâche par parcours** · **Résultat attendu**.
> Les durées sont indicatives (~55–60 min par niveau en séance, le reste à faire chez soi).

### 🟢 NIVEAU DÉBUTANT — « Parler à Claude & maîtriser son contexte »

**Point de départ** : projet avec données + code de départ partiel. **Pas** de CLAUDE.md, `docs/` vide, pas de `.claude/`.

| # | Étape | Notions Claude Code | DE (One Piece) | DS (Pokémon) | DA (Marvel) | ⏱ |
|---|---|---|---|---|---|---|
| B1 | **Premier contact** | Lancer `claude`, `/help`, `/status`, `/model`, `/config`, `Esc` (interrompre), `Esc Esc` (rewind), `!` (shell), `Shift+Tab` (modes), `@fichier` | « Explique-moi ce projet » → constater les limites sans contexte | idem | idem | 8 |
| B2 | **Prompting** | Anatomie d'un bon prompt (objectif, contexte, contraintes, format, vérification). Exercice « améliore ce mauvais prompt » | Prompt faible vs fort sur la description des sources | idem sur les données de combat | idem sur les données personnages | 8 |
| B3 | **Construire le contexte** | `/init`, critique et réécriture du CLAUDE.md (glossaire, conventions, commandes), README.md, hiérarchie CLAUDE.md (utilisateur `~/.claude/` vs projet), `/memory` et mémoire auto | Glossaire métier pirate, conventions SQL | Glossaire Pokémon, conventions ML | Glossaire Marvel, conventions SQL et rapport | 10 |
| B4 | **Gérer le contexte** | `/context`, `/clear` vs `/compact [instructions]`, `/resume`, `claude --continue`, quand repartir de zéro, `@` ciblé vs « lis tout » | Avant/après : même question avec et sans CLAUDE.md | idem | idem | 8 |
| B5 | **Plan puis exécution** | Plan mode, relire et amender un plan, accepter ou refuser les edits, relire les diffs | Staging (bronze → silver) de `characters` et `crews` + tests dbt de base | Script d'EDA + baseline (régression logistique) | 3 requêtes métier DuckDB + 1re page HTML | 12 |
| B6 | **Vérifier** | Demander à Claude de vérifier, croiser les résultats, ne pas faire confiance → découverte des défauts cachés | Incohérences de bounties et doublons | Résultat « trop beau » → fuite de données | Totaux de box-office faux | 8 |
| B7 | **Documenter & committer** | Faire écrire `docs/METHOD.md`, `IMPROVEMENT.md`, une décision ; commit conventionnel via Claude. 🔐 Sécurité : modes de permission, ne pas envoyer de données sensibles | | | | 6 |

**✅ Definition of Done (Débutant)**
- [ ] CLAUDE.md et README.md écrits et relus par le participant
- [ ] `docs/METHOD.md` + `docs/IMPROVEMENT.md` + au moins 1 décision documentée
- [ ] Livrable technique : **DE** `dbt build` vert sur les modèles silver · **DS** `python src/train.py` affiche les métriques baseline · **DA** `python src/build_report.py` produit `report.html` (3 KPI + 1 graphique)
- [ ] Au moins 2 défauts cachés identifiés et notés dans `IMPROVEMENT.md`
- [ ] Au moins 3 commits conventionnels
- [ ] `python workshop.py check` → vert

---

### 🟡 NIVEAU INTERMÉDIAIRE — « Construire son harnais »

**Point de départ** : résultat type du niveau Débutant (CLAUDE.md, docs, silver/baseline/1re page). **Pas** de `.claude/`.

| # | Étape | Notions Claude Code | DE                                                                    | DS                                                     | DA                                                   | ⏱ |
|---|---|---|-----------------------------------------------------------------------|--------------------------------------------------------|------------------------------------------------------|---|
| I1 | **Settings & permissions** | `.claude/settings.json` : `allow` / `deny` / `ask`, projet vs utilisateur vs local. 🔐 deny sur `.env` | Autoriser `dbt *`, interdire `rm`                                     | Autoriser `python`/`pytest`                            | Autoriser `python`/`duckdb`                          | 8 |
| I2 | **Slash command / skill** | Créer un skill (`SKILL.md`, arguments, fichiers associés) ; différence command vs skill | `/data-quality` : rapport qualité d'un modèle                         | `/experiment` : entraîne, évalue et journalise         | `/insight` : question métier → SQL → paragraphe      | 10 |
| I3 | **Hooks** | `PreToolUse` (bloquer `.env` et `solutions/`), `PostToolUse` (format/lint auto), `Stop` (rappel doc) | sqlfluff après chaque edit SQL                                        | ruff + pytest                                          | ruff + validation HTML                               | 10 |
| I4 | **Subagents** | Créer un agent (`.claude/agents/`), outils restreints, isolation du contexte, lancement en parallèle | `dbt-reviewer`                                                        | `leakage-auditor`                                      | `sql-reviewer`                                       | 10 |
| I5 | **🔐 Prompt injection** | Les données sont une entrée non fiable : repérer l'injection cachée, comprendre le risque, se protéger | Suppression de tout sauf d'un fichier expliquant ce qu'il s'est passé | idem                                                   | idem| 7 |
| I6 | **Feature complète avec le harnais** | Utiliser tout le harnais sur une vraie tâche + `/code-review` | Marts gold (threat index par équipage) + tests                        | Feature engineering (avantage de type) + app Streamlit | Rapport multi-sections + section qualité des données | 12 |
| I7 | **Docs & commit** | Mettre à jour les docs et la décision ; le harnais lui-même est documenté |                                                                       |                                                        |                                                      | 5 |

**✅ Definition of Done (Intermédiaire)**
- [ ] `.claude/settings.json` avec au moins 1 `allow` et 1 `deny`, `.env` illisible par Claude (check auto)
- [ ] Au moins 1 skill fonctionnel, au moins 1 hook actif, au moins 1 subagent
- [ ] Prompt injection identifiée et documentée
- [ ] Livrable : **DE** marts gold + tests verts · **DS** `streamlit run app.py` fonctionnel, métrique ≥ baseline sans fuite · **DA** rapport HTML multi-sections
- [ ] `python workshop.py check` → vert

---

### 🔴 NIVEAU CONFIRMÉ — « Vrai projet : tickets, automatisation, packaging »

**Point de départ** : projet « réaliste » avec harnais de base, backlog de tickets, historique git.

| # | Étape | Notions Claude Code | DE | DS | DA | ⏱ |
|---|---|---|---|---|---|---|
| A1 | **MCP : gestionnaire de tickets** | `claude mcp add`, `.mcp.json`, scopes, lire et mettre à jour des tickets depuis Claude | Ticket : ingestion JSON des sightings | Ticket : réentraînement + nouveau modèle | Ticket : demande stakeholder | 10 |
| A2 | **Ticket → livraison** | Workflow complet : lire le ticket → plan → implémentation → tests → doc → commit → ticket fermé | | | | 12 |
| A3 | **Headless & automatisation** | `claude -p`, `--output-format json`, `--allowedTools`, script ou pre-commit. 🔐 risques en mode non interactif | Contrôle qualité automatique | Rapport d'entraînement auto | Génération planifiée du rapport | 8 |
| A4 | **Plugin** | Packager skills + agents + hooks en plugin, marketplace locale, installation dans un autre projet | | | | 10 |
| A5 | **Mon harnais personnel** | Rétrospective : ce que je garde, je déplace dans `~/.claude/` ce qui me suit partout, output styles / statusline (bonus) | | | | 5 |
| A6 | **Parallélisme** | Git worktrees + plusieurs sessions / subagents sur 2 tickets en parallèle | | | | 10 |

**✅ Definition of Done (Confirmé)**
- [ ] Serveur MCP connecté, au moins 1 ticket traité de bout en bout et fermé via Claude
- [ ] Au moins 1 commande `claude -p` scriptée et fonctionnelle
- [ ] Plugin installable contenant au moins 1 skill + 1 agent + 1 hook
- [ ] Livrable : **DE** sightings ingérés + snapshots de bounty · **DS** modèle v2 documenté · **DA** rapport régénéré automatiquement
- [ ] `docs/` à jour et `python workshop.py check` → vert

---

## 6. Structure du repo ✏️

```
claude-code-workshop/
├── README.md                 # Démarrage en 3 commandes
├── workshop.py               # CLI multi-OS : start / skip / check / reset (remplace make, absent sous Windows)
├── setup/                    # Vérification de l'environnement (Python, uv, git, claude)
├── slides/                   # PowerPoint socle + fiche mémo
├── facilitator/              # Guide animateur, timing, défauts cachés, FAQ
├── mcp/ticket_tracker/       # Serveur MCP local de tickets (voir ❓ Q1)
└── tracks/
    ├── de_one_piece/
    │   ├── steps/{beginner,intermediate,advanced}/NN-*.md
    │   ├── starters/{beginner,intermediate,advanced}/   # point de départ de chaque niveau
    │   ├── solutions/{beginner,intermediate,advanced}/step-NN/
    │   └── checks/                                    # checks auto par niveau
    ├── ds_pokemon/ …
    └── da_marvel/ …
```

`python workshop.py start --track de --level intermediate` → copie le starter dans `workspace/`, `git init`, c'est prêt.
`python workshop.py skip --step 4` → applique l'état corrigé jusqu'à l'étape 4.
`python workshop.py check` → vérifie la Definition of Done du niveau.

### Format d'une étape ✏️
```
# Step N — <titre>
🎯 Objective        (ce qu'on doit obtenir, pas comment)
🧠 Claude Code concept (la notion travaillée, 3-5 lignes)
❓ Guiding questions (3-4 questions pour réfléchir)
💬 Prompt tip        (weak vs strong)
<details>Hint 1</details> <details>Hint 2</details> <details>Solution prompt</details>
✅ Done when         (critères vérifiables)
🚀 Going further     (optionnel)
```

---

## 7. Questions tranchées 🔒

| # | Question | Décision |
|---|---|---|
| Q1 | **Gestionnaire de tickets pour le MCP** | Serveur MCP **local fourni** (Python, SDK MCP officiel, transport stdio), tickets en JSON/SQLite. Doit refléter le **vrai fonctionnement d'un MCP** : tools, resources, `claude mcp add`, `.mcp.json`, scopes, approbation des serveurs |
| Q2 | **Distribution du repo** | Repo **public** sur le compte GitHub de Théo, cloné en HTTPS (aucun compte requis) |
| Q3 | **Gestionnaire Python** | `uv` |
| Q4 | **Postes Windows** | Git for Windows dans les prérequis + vérifié par le script `setup` (nécessaire pour git et pour Claude Code) |
| Q5 | **Modèle** | Conception avec Opus, **tests avec Sonnet** pour mesurer les écarts et valider que tout fonctionne |
| Q6 | **Données réelles** | Données réelles conservées (licences vérifiées) + défauts injectés par script, avec un **registre historisé des défauts** (`facilitator/defects_registry.md`) |
| Q7 | **Contenu Débutant** | B1–B7 validés pour l'instant, à ajuster après la session test |
| Q8 | **Sécurité** | Débutant = permissions + données sensibles + diffs · Intermédiaire = `.env` + prompt injection · Confirmé = headless |
| Q9 | **Mémoire auto / CLAUDE.md utilisateur** | Montrés en **Débutant** (B3) |
