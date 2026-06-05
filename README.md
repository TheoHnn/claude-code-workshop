# 🏴‍☠️ One Piece Data Grand Line — Atelier Claude Code

> *"Les rêves ne s'arrêtent jamais !"*

---

## 🌊 Contexte : World Government Data Bureau

Tu viens d'être recruté(e) par le **World Government Data Bureau**, une équipe data
chargée d'analyser les menaces pirates sur toutes les mers.

Ton pipeline alimente le **dashboard Marine Central** consulté chaque jour par
l'état-major pour décider des priorités d'intervention.

Le problème ? Le pipeline est **en panne**. Les données sont là, les modèles SQL sont
à moitié écrits, et le code Python est truffé de bugs. Le quartier général attend les
résultats **d'ici la fin de la session**.

Heureusement, tu as un atout secret : **Claude Code**. 🤖

> 💡 **Pas fan de One Piece ?** Pas de souci — le contexte est juste un habillage fun.
> Les missions sont 100% data engineering : Python, dbt, SQL, DuckDB.

---

## 📁 Données disponibles

| Fichier | Contenu |
|---------|---------|
| `data/raw/characters.csv` | 60 personnages avec bounty (prime), fruit du démon, haki |
| `data/raw/crews.csv` | 15 équipages avec niveau de menace et région maritime |
| `data/raw/devil_fruits.csv` | 25 pouvoirs spéciaux répertoriés |
| `data/raw/bounty_history.csv` | 80 évolutions de prime avec motif |

---

## 🗺️ Déroulé de l'atelier (1h30)

| # | Étape | Thème Claude Code | Durée |
|---|-------|-------------------|-------|
| 1 | [⚓ Embarquement](steps/step1_init/) | `/init`, `/model`, `@fichier` | 10 min |
| 2 | [🔍 Exploration](steps/step2_exploration/) | `/thinking`, `/plan` | 15 min |
| 3 | [🐛 Debug](steps/step3_debug/) | Correction itérative + `/compact` | 20 min |
| 4 | [🔨 Modèles dbt](steps/step4_dbt/) | SQL + tests de qualité | 20 min |
| 5 | [⚡ Skills](steps/step5_skill/) | Commandes personnalisées | 15 min |
| 6 | [🚀 Avancé *(bonus)*](steps/step6_advanced/) | Hooks, MCP, Agents | 10 min |

---

## ⚡ Démarrage rapide

### 1. Ouvrir le Codespace

Clique sur **Code → Codespaces → Create codespace on main** depuis GitHub.

L'environnement s'installe automatiquement (Python 3.11, dbt, DuckDB, Claude Code).

### 2. Vérifier la clé API

```bash
echo $ANTHROPIC_API_KEY   # doit afficher sk-ant-...
```

Si vide : va dans les **Codespace Secrets** et ajoute `ANTHROPIC_API_KEY`.

### 3. Lancer Claude Code

```bash
claude
```

### 4. Première commande

Une fois dans Claude Code, tape :

```
/init
```

Claude va analyser le projet et tu seras prêt(e) pour l'étape 1 ! 🎉

---

## 🛠️ Stack technique

- **Python 3.11** + pandas — pipeline de métriques
- **dbt-core** + **dbt-duckdb** — transformations SQL
- **DuckDB** — base de données analytique locale (pas de serveur)
- **Claude Code** — ton copilote IA
- **GitHub Codespace** — environnement cloud prêt à l'emploi

---

## 📂 Structure du repo

```
claude-code-workshop/
├── .devcontainer/          # ⚙️  Config Codespace (auto-install)
├── data/
│   └── raw/                # 📊 Données sources (ne pas modifier !)
├── dbt_project/            # 🔨 Modèles SQL (staging + marts)
├── src/                    # 🐍 Code Python (pipeline + utils)
├── steps/                  # 📋 Instructions par étape de l'atelier
├── .claude/
│   └── commands/           # ⚡ Skills Claude Code personnalisés
├── CLAUDE.md               # 🤖 Contexte projet pour Claude
└── requirements.txt        # 📦 Dépendances Python
```

---

## 📏 Règles du jeu

1. 🚫 Ne jamais modifier `data/raw/` — données source sacrées
2. 📋 `/plan` avant toute modification importante
3. 💾 `git commit` après chaque étape réussie
4. 🤔 En cas de blocage : `/thinking` est ton ami

---

*Atelier eXaltemps 2026 — eXalt Value | Propulsé par Claude Code & Anthropic* 🤖
