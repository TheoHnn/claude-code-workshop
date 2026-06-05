# 🔍 Étape 2 — Exploration en profondeur

> *"Comprendre avant d'agir. Planifier avant de coder."*

**Durée : 15 minutes** | Commandes : `/thinking`, `/plan`, `@fichier`

---

## 🗺️ Situation

Le projet est analysé. Maintenant il faut **comprendre en profondeur** — pas juste
savoir que le fichier existe, mais comprendre la logique métier derrière chaque choix.

Et avant de modifier quoi que ce soit, on planifie. Toujours.

---

## 🎯 Missions

### Mission 1 — Raisonnement approfondi avec `/thinking`

Active le mode de réflexion étendue, puis pose une question complexe :

```
/thinking

Quelle est la logique métier derrière le threat_index dans @src/pipeline.py ?
Est-ce que la formule a du sens pour évaluer la menace d'un équipage pirate ?
Quelles améliorations proposerais-tu ?
```

Observe comment Claude :
- 🧠 Décompose le problème étape par étape **avant** de répondre
- 🔎 Identifie les hypothèses implicites
- 💡 Te donne une analyse fondée plutôt qu'une réponse immédiate

> **⚖️ Compare** avec une question posée sans `/thinking` — la différence est frappante.

---

### Mission 2 — Planifier avant de coder avec `/plan`

Avant de toucher le code, demande un plan :

```
/plan

Je veux ajouter une nouvelle métrique "pirate_power_score" dans @src/pipeline.py
qui combine :
- Le bounty individuel (50%)
- La maîtrise du haki : 1 point par type maîtrisé (30%)
- Le type de fruit du démon : Logia=3pts, Zoan=2pts, Paramecia=1pt (20%)

Fais d'abord un plan détaillé avant toute modification.
```

**✋ Valide le plan** avant qu'il écrive une seule ligne. C'est toi le chef de projet.

---

### Mission 3 — Schéma ASCII du flow de données

```
Génère un schéma ASCII du flow de données complet du projet :
depuis les CSV bruts jusqu'au rapport final de pipeline.py,
en passant par les modèles dbt staging et marts.
```

Le schéma doit montrer clairement quelles données transitent entre chaque étape.

---

### Mission 4 — Question métier sur les données brutes

```
En utilisant @data/raw/characters.csv et @data/raw/crews.csv,
réponds à cette question stratégique :
Quel équipage a le meilleur ratio devil_fruit / membre parmi les équipages de New World ?
Est-ce cohérent avec leur threat_level ?
```

---

## 💡 Tips

- 🧠 `/thinking` est précieux pour les questions **complexes ou ambiguës** — il force
  Claude à raisonner avant de conclure
- 📋 `/plan` avant toute modification importante = moins de surprises = moins de rollbacks
- 📊 Claude peut lire et analyser des CSV directement avec `@` — pas besoin de Python
- ✅ Un bon plan répond à : *Quoi ? Où ? Comment ? Quel impact ?*

---

## ✅ Critère de succès

- 📋 Tu as un plan validé et détaillé pour ajouter `pirate_power_score`
- 🔄 Tu comprends le flow complet : CSV → staging → marts → pipeline.py
- 📊 Tu peux répondre à la question métier sur les ratios devil_fruit

*Prêt(e) à chasser les bugs ? Direction l'étape 3. 🐛*
