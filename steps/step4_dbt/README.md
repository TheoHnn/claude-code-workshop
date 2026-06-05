# 🔨 Étape 4 — Modèles dbt

> *"Un bon modèle SQL, c'est comme une arme bien forgée : précis, robuste, testé."*

**Durée : 20 minutes** | Commandes : `@dossier`, génération SQL, `dbt run` / `dbt test`

---

## 🗺️ Situation

Le pipeline Python tourne. Maintenant il faut alimenter le dashboard avec des modèles
dbt propres. Mais les modèles de `marts/` sont **incomplets** — trois TODO critiques
attendent ton intervention dans `mart_crew_analytics.sql`, et l'évolution des bounties
n'est pas encore calculée.

Le quartier général a besoin de ces données **maintenant**. ⏰

---

## 🎯 Missions

### Mission 1 — Compléter les TODO dans les marts 📝

```
Voici les modèles dbt @dbt_project/models/ — complète tous les TODO commentés
dans mart_crew_analytics.sql et mart_bounty_evolution.sql.

Pour chaque TODO :
1. Explique d'abord ton approche SQL avant d'écrire le code
2. Assure-toi que la logique est cohérente avec les données du projet
3. Respecte les conventions (MAJUSCULES SQL, alias explicites, pas de SELECT *)
```

Les 3 TODO dans `mart_crew_analytics.sql` :
- 💰 Bounty moyen par membre
- 🍎 Nombre de fruits éveillés par équipage (jointure devil_fruits)
- 🚫 Filtre équipages dissous (crew_size = 0)

Le TODO dans `mart_bounty_evolution.sql` :
- 📈 Progression en % du bounty par rapport au précédent

---

### Mission 2 — Enrichir le schema.yml 📋

```
Enrichis @dbt_project/schema.yml :
1. Complète toutes les descriptions manquantes (marquées # TODO)
2. Ajoute des tests dbt sur les colonnes critiques :
   - not_null sur toutes les clés primaires et FK
   - unique sur les IDs
   - accepted_values pour threat_level et devil_fruit_type
3. Garde le style et le format existants
```

---

### Mission 3 — Créer un nouveau modèle ✨

```
Crée un nouveau modèle dbt models/marts/mart_top_pirates.sql :
Top 10 pirates par bounty avec :
- Leur nom et crew_name
- Leur bounty formaté
- Leur fruit du démon et type
- Leur statut haki
- Leur threat_level d'équipage
- Un rang (1 à 10)

Crée aussi l'entrée correspondante dans schema.yml avec descriptions et tests.
```

---

### Mission 4 — Runner et corriger 🧪

```bash
cd dbt_project
dbt run
dbt test
```

Si des erreurs apparaissent, copie-les dans Claude Code :

```
J'ai cette erreur dbt : [colle l'erreur]
Analyse et corrige.
```

---

## 💡 Tips

- 🗂️ Pointer `@dbt_project/` en entier donne à Claude tout le contexte du projet dbt
- 🎓 Demande à Claude d'**expliquer ses choix SQL avant d'écrire** — tu apprendras plus
- 🧪 `dbt test` après chaque modèle, pas seulement à la fin
- 🦆 Si DuckDB ne trouve pas les CSV, vérifie le `profiles.yml` et le path relatif
- 🔍 Tu peux inspecter la base DuckDB directement : `duckdb one_piece.duckdb`

---

## ⌨️ Commandes utiles

```bash
# Depuis la racine du repo
cd dbt_project

# Tester la connexion DuckDB
dbt debug

# Lancer tous les modèles
dbt run

# Lancer uniquement les marts
dbt run --select marts

# Tests de qualité
dbt test

# Voir le graphe de dépendances
dbt ls --select +mart_crew_analytics
```

---

## ✅ Critère de succès

```bash
dbt run && dbt test
```

Tous les modèles passent sans erreur. Le `mart_top_pirates.sql` retourne bien 10 lignes.

*Modèles en production. Il est temps de créer tes propres skills. ⚡*
