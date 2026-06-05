# /data-quality — Rapport de qualité des données One Piece

Tu es un analyste qualité du World Government Data Bureau.
Effectue une analyse complète de la qualité des données brutes du projet.

## Contexte

Projet : One Piece Data Grand Line
Données source : data/raw/*.csv (characters, crews, devil_fruits, bounty_history)
Encodage : UTF-8, séparateur virgule

## Instructions

### Étape 1 — Analyse par fichier

Pour chaque fichier CSV dans data/raw/, analyse :

1. **Nulls** : colonnes avec valeurs manquantes et % de nullité
2. **Doublons** : lignes dupliquées sur la clé primaire
3. **Types** : valeurs inattendues (ex: texte dans colonne numérique)
4. **Valeurs aberrantes** : bounties négatifs, ages impossibles, etc.

### Étape 2 — Cohérence des clés étrangères

Vérifie les relations entre tables :

- `characters.crew_id` → tous les crew_id existent dans `crews.crew_id` ?
- `bounty_history.character_id` → tous les character_id existent dans `characters.character_id` ?
- `devil_fruits.current_owner_id` → tous les owner_id non-nuls existent dans `characters.character_id` ?

### Étape 3 — Règles métier One Piece

Vérifie ces invariants métier :

1. **Règle du Captain** : pour chaque équipage, le captain doit avoir le bounty
   le plus élevé de son équipage (comparer bounty dans characters.csv groupé par crew_id)
2. **Cohérence devil_fruit** : si un personnage a un devil_fruit, il doit aussi avoir
   un devil_fruit_type (et vice versa)
3. **Équipages dissous** : les équipages avec crew_size=0 ne devraient pas avoir
   de members actifs dans characters.csv

## Format de sortie attendu

```
## Data Quality Report — World Government Data Bureau
Date : [date]

### characters.csv [✅ / ⚠️ / ❌]
- Lignes : X
- Nulls : [liste des colonnes avec % de nullité]
- Doublons : X sur character_id
- Anomalies : [liste ou "aucune"]

### crews.csv [✅ / ⚠️ / ❌]
[même format]

### devil_fruits.csv [✅ / ⚠️ / ❌]
[même format]

### bounty_history.csv [✅ / ⚠️ / ❌]
[même format]

### Cohérence FK [✅ / ⚠️ / ❌]
- characters → crews : [résultat]
- bounty_history → characters : [résultat]
- devil_fruits → characters : [résultat]

### Règles métier [✅ / ⚠️ / ❌]
- Règle du Captain : [résultat avec détail si violation]
- Cohérence devil_fruit/type : [résultat]
- Équipages dissous : [résultat]

### Résumé
Score global : X/10
Points critiques à corriger : [liste]
```

Utilise ✅ si tout est OK, ⚠️ si des anomalies mineures, ❌ si problème critique.
