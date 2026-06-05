# 🤖 CLAUDE.md — World Government Data Bureau

## 🌊 Contexte du projet

Tu travailles pour le **World Government Data Bureau**, une équipe data stratégique
chargée d'analyser les données des pirates et équipages qui sillonnent la Grand Line.

Notre pipeline alimente le **dashboard Marine Central** utilisé par l'état-major pour :
- 💰 Suivre les **bounties** (primes) en temps réel par pirate et par équipage
- ⚠️ Évaluer les **niveaux de menace** (threat_level) par région maritime
- 🍎 Analyser la distribution des **fruits du démon** (devil fruits) et du **haki**
- 🗺️ Anticiper les mouvements des équipages à haute priorité

**Stack technique :** Python (pandas) + dbt + DuckDB + GitHub Codespace

---

## 🏗️ Architecture du projet

```
claude-code-workshop/
├── data/raw/           # Données brutes (CSV) — source de vérité
│   ├── characters.csv  # 60 personnages avec bounty, fruit, haki
│   ├── crews.csv       # 15 équipages avec niveau de menace
│   ├── devil_fruits.csv# 25 pouvoirs spéciaux recensés
│   └── bounty_history.csv # 80 évolutions de bounty
├── src/
│   ├── pipeline.py     # Pipeline de calcul des métriques
│   └── utils.py        # Fonctions utilitaires
├── dbt_project/        # Modèles de transformation SQL (DuckDB)
│   └── models/
│       ├── staging/    # Nettoyage et cast des données brutes
│       └── marts/      # Agrégations métier pour le dashboard
└── steps/              # Étapes de l'atelier de formation
```

---

## 📐 Conventions de code

### 🐍 Python
- **snake_case** pour tous les noms de variables, fonctions et fichiers
- Docstrings obligatoires sur toutes les fonctions publiques (format Google)
- Type hints encouragés
- Pas de variables cryptiques : `df_characters` plutôt que `df2` ou `tmp`

### 🗄️ SQL (dbt)
- **MAJUSCULES** pour les mots-clés SQL : `SELECT`, `FROM`, `WHERE`, `JOIN`, `GROUP BY`
- snake_case pour les noms de colonnes et tables
- Toujours utiliser des alias explicites : `SUM(bounty) AS total_bounty`
- Pas de `SELECT *` dans les modèles marts
- Chaque modèle dbt commence par `{{ config(...) }}` si besoin

### 🔀 Git
- Messages de commit en anglais, format : `type(scope): description`
- Types : `feat`, `fix`, `refactor`, `docs`, `test`

---

## 📖 Glossaire métier

> Ces termes correspondent aux colonnes et valeurs dans les CSV — pas besoin de connaître l'univers One Piece pour les comprendre.

| Terme | Définition data |
|-------|-----------------|
| **Bounty** | Prime officielle en Berries émise sur un pirate — proxy du niveau de dangerosité |
| **Devil Fruit** | Capacité spéciale d'un personnage ; colonne `devil_fruit` dans characters |
| **Devil Fruit Type** | Catégorie du pouvoir : Paramecia, Zoan ou Logia |
| **Haki** | Maîtrise d'une force de combat ; types : `observation`, `armement`, `conquérant` |
| **Threat Level** | Niveau de menace calculé de l'équipage : Low → Medium → High → Critical |
| **Threat Index** | Score composite (bounty + devil_fruit_rate + haki_mastery) entre 0 et 1 |
| **Crew** | Équipage pirate, identifié par `crew_id` |
| **Sea Region** | Zone maritime : East Blue, West Blue, North Blue, South Blue, Grand Line, New World |
| **Awakened** | Pouvoir éveillé — capacités décuplées, `is_awakened = true` dans devil_fruits |
| **Berries** | Unité monétaire du monde fictif, utilisée pour les bounties |

---

## 🔗 Schéma des données

### Relations entre tables
```
crews (crew_id) ──< characters (crew_id)
characters (character_id) ──< bounty_history (character_id)
characters (character_id) ──< devil_fruits (current_owner_id)  [nullable]
```

### ✅ Valeurs acceptées

| Colonne | Valeurs valides |
|---------|----------------|
| `devil_fruit_type` | Paramecia, Zoan, Logia |
| `haki` | observation, armement, conquérant, observation+armement, armement+conquérant, observation+armement+conquérant |
| `threat_level` | Low, Medium, High, Critical |
| `sea_region` | East Blue, West Blue, North Blue, South Blue, Grand Line, New World |
| `role` | captain, combattant, navigateur, médecin, cuisinier, tireur, archéologue, charpentier, musicien, timonier, commandant, chef d'état-major, agent, vice-amiral, amiral |

---

## 📏 Règles de l'atelier

1. 🚫 **Ne jamais modifier les fichiers `data/raw/`** — ce sont les données source
2. 📋 **Toujours faire un `/plan` avant une modification importante** dans Claude Code
3. 💾 **Committer après chaque étape** avec un message descriptif
4. 🎯 **Utiliser `@fichier` pour cibler le contexte** — évite de polluer la conversation
5. 🧪 **`dbt test` après chaque nouveau modèle** — les tests sont ton filet de sécurité
6. 🦆 Les modèles dbt tournent avec DuckDB local — fichier `one_piece.duckdb` généré automatiquement

---

## ⌨️ Commandes utiles

```bash
# Pipeline Python
python src/pipeline.py

# dbt
cd dbt_project && dbt debug          # Tester la connexion
cd dbt_project && dbt run            # Lancer tous les modèles
cd dbt_project && dbt test           # Lancer les tests
cd dbt_project && dbt run -s marts   # Lancer uniquement les marts

# Tests Python
pytest tests/ -v
```

---

## 🎓 Contexte de formation

Cet atelier fait partie du programme de formation interne **eXaltemps 2026** organisé par eXalt Value.
Durée : 1h30 | Niveau : intermédiaire | Prérequis : Git + Python/SQL
