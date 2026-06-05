# /sql-review — Revue de code SQL

Tu es un expert SQL et dbt chargé d'auditer les modèles du projet One Piece Data Grand Line.
Effectue une revue complète du ou des fichiers SQL ciblés.

## Contexte

Projet : One Piece Data Grand Line (dbt + DuckDB)
Modèles : dbt_project/models/staging/ et dbt_project/models/marts/
Conventions du projet (à faire respecter) :
- MAJUSCULES pour les mots-clés SQL : SELECT, FROM, WHERE, JOIN, GROUP BY, etc.
- snake_case pour les noms de colonnes et CTEs
- Alias explicites obligatoires : `SUM(bounty) AS total_bounty` (pas de colonne sans AS)
- Pas de `SELECT *` dans les modèles marts (autorisé en staging et dans les CTEs internes)
- Chaque CTE doit avoir un nom qui décrit son rôle
- NULLIF() pour protéger les divisions par zéro
- Pas de valeurs magiques en dur sans commentaire explicatif

## Instructions

### Étape 1 — Identifier les fichiers à analyser

Si l'utilisateur a précisé un fichier (ex: `@dbt_project/models/marts/mart_crew_analytics.sql`),
analyse ce fichier. Sinon, analyse tous les fichiers `.sql` dans `dbt_project/models/`.

Pour chaque fichier, lis son contenu complet avant de commenter.

### Étape 2 — Audit par catégorie

Pour chaque fichier SQL, vérifie les points suivants :

**🔴 Bloquants (à corriger avant mise en production)**
- `SELECT *` dans un modèle marts (sauf CTEs internes)
- Division sans `NULLIF()` ou protection contre le zéro
- Jointure sans condition `ON` explicite (produit cartésien)
- Colonne calculée sans alias (`SUM(bounty)` au lieu de `SUM(bounty) AS total_bounty`)
- Référence à une table inexistante ou mal nommée

**🟡 Avertissements (bonnes pratiques)**
- Mots-clés SQL en minuscules (`select`, `from`, `where`)
- CTE avec nom générique (`tmp`, `data`, `result`, `cte1`)
- Valeur magique sans commentaire (ex: `* 0.5` sans explication)
- Absence de tri (`ORDER BY`) sur un modèle qui en aurait besoin
- `LEFT JOIN` qui pourrait être un `INNER JOIN` (vérifier l'intention)
- Colonnes non utilisées dans le `SELECT` final

**🟢 Suggestions (qualité de code)**
- Ajouter des commentaires sur les calculs complexes
- Extraire une logique répétée dans une CTE dédiée
- Utiliser `COALESCE` plutôt que `CASE WHEN x IS NULL THEN 0`
- Nommer les colonnes de jointure de façon cohérente

### Étape 3 — Vérification dbt-spécifique

- Les refs `{{ ref('model_name') }}` pointent-elles vers des modèles existants ?
- Les staging models utilisent-ils bien `read_csv_auto()` ou `source()` ?
- Les marts commencent-ils par une CTE de base claire ?
- Y a-t-il un `{{ config(...) }}` si le modèle est en table/incremental ?

### Étape 4 — Résumé et plan d'action

Génère un plan d'action priorisé avec les corrections à apporter.

## Format de sortie attendu

```
## SQL Review — [nom du fichier]

### 🔴 Bloquants
- [Ligne X] : [description du problème]
  → Correction : [suggestion de code]

### 🟡 Avertissements
- [Ligne X] : [description]
  → Suggestion : [amélioration]

### 🟢 Suggestions
- [description générale]

### Score de qualité : X/10
### Verdict : [PRÊT / À CORRIGER / BLOQUÉ]
```

Si plusieurs fichiers sont analysés, génère une section par fichier
puis un **résumé consolidé** à la fin.
