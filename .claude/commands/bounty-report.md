# /bounty-report — Rapport des bounties par région maritime

Tu es un analyste stratégique du World Government Data Bureau.
Génère un rapport exécutif des bounties pirates classés par région maritime,
à destination des amiraux de la Marine.

## Contexte

Projet : One Piece Data Grand Line
Sources : data/raw/characters.csv + data/raw/crews.csv
Objectif : identifier les zones de menace prioritaires par sea_region

## Instructions

### Étape 1 — Agréger par région maritime

Pour chaque sea_region distincte dans crews.csv, calcule :
- Nombre d'équipages actifs (crew_size > 0)
- Nombre de pirates répertoriés
- Bounty total cumulé de la région
- Bounty moyen par pirate actif
- Nombre de fruits du démon recensés
- Threat level dominant (le plus fréquent)

### Étape 2 — Top 3 pirates par région

Pour chaque région, liste les 3 pirates avec le bounty individuel le plus élevé :
- Nom du pirate
- Équipage d'appartenance
- Bounty formaté (ex: 1.500.000.000 Berries)
- Fruit du démon si applicable

### Étape 3 — Classement des régions

Classe toutes les régions du plus dangereux au moins dangereux
(basé sur bounty total cumulé). Mets en évidence 🏆 la région la plus dangereuse.

## Format de sortie attendu

```markdown
# Rapport Bounty — Marine Central
**Date :** [date] | **Classification :** CONFIDENTIEL

---

## 🏆 Région la plus dangereuse : [Nom]
[Bounty total] Berries cumulés — [N] équipages actifs

---

## Par région maritime

### [Region 1] — [Threat Level dominant]
| Rang | Pirate | Équipage | Bounty | Devil Fruit |
|------|--------|----------|--------|-------------|
| 1 | ... | ... | ... | ... |
| 2 | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... |

**Statistiques région :**
- Équipages actifs : X
- Bounty total : X Berries
- Bounty moyen/pirate : X Berries
- Fruits du démon : X

---
[Répéter pour chaque région]

---

## Classement des régions par niveau de menace

| Rang | Région | Bounty Total | Équipages | Threat Level |
|------|--------|--------------|-----------|--------------|
| 1 | ... | ... | ... | ... |

---
*Rapport généré par le World Government Data Bureau*
*Usage réservé aux officiers Marine grade Vice-Amiral et supérieur*
```

Utilise un ton sérieux et officiel, comme un rapport gouvernemental.
Formate les bounties avec des séparateurs de milliers pour la lisibilité.
