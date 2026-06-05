# ⚓ Étape 1 — Embarquement

> *"On ne touche pas un projet inconnu sans l'avoir d'abord compris."*

**Durée : 10 minutes** | Commandes : `/init`, `/model`, `@fichier`

---

## 🗺️ Situation de départ

Tu viens d'arriver au World Government Data Bureau. Le projet est là, les données
sont là — mais tu ne connais rien de l'architecture. Avant de toucher quoi que ce
soit, tu dois **comprendre** ce à quoi tu as affaire.

C'est exactement pour ça que Claude Code existe.

---

## 🎯 Missions

### Mission 1 — Analyser le projet avec `/init`

Lance `/init` dans Claude Code et observe ce qu'il détecte automatiquement.

```
/init
```

Claude va :
- 📂 Scanner la structure du repo
- ⚙️ Lire les fichiers de configuration (`dbt_project.yml`, `requirements.txt`...)
- 📝 Générer ou enrichir le `CLAUDE.md` avec ce qu'il a trouvé
- 🗺️ Te donner une vue d'ensemble du projet

> **👀 Observe attentivement** : que détecte-t-il ? Quelles technologies identifie-t-il ?
> Quelles conventions propose-t-il ?

---

### Mission 2 — Choisir son modèle avec `/model`

```
/model
```

Explore les options disponibles et comprends la différence :
- ⚡ **Sonnet** : rapide, idéal pour les tâches courantes (debug, complétion, Q&A)
- 🧠 **Opus** : plus puissant, pour les problèmes complexes (architecture, raisonnement)

Pour cet atelier, Sonnet suffit largement. Garde Opus pour les moments où tu es vraiment bloqué.

---

### Mission 3 — Explorer les données avec `@`

Sans ouvrir un seul fichier manuellement, demande à Claude d'analyser la structure :

```
Analyse @data/raw/characters.csv et dis-moi :
1. Quelles sont les colonnes et leurs types attendus ?
2. Combien de personnages n'ont pas de fruit du démon ?
3. Qui a le bounty le plus élevé ?
```

Puis pour une vue d'ensemble de l'architecture :

```
Donne-moi une vue d'ensemble de @src/ et @dbt_project/ :
comment les données circulent-elles dans ce projet ?
```

---

### Mission 4 — Le test des 3 phrases

Sans regarder le README, explique à ton voisin ce que fait ce projet en 3 phrases,
en te basant uniquement sur ce que Claude t'a dit.

---

## 💡 Tips

- 🚀 `/init` est **toujours** la première chose à faire sur un projet inconnu
- 🎯 `@` est ton meilleur allié pour cibler du contexte précis sans polluer la conversation
- 🔗 Tu peux combiner plusieurs `@` dans un même message : `@src/ @dbt_project/ @CLAUDE.md`
- 🤖 Claude Code lit les fichiers à ta place — tu n'as pas besoin d'ouvrir `cat` ou l'éditeur

---

## ✅ Critère de succès

Tu peux expliquer en 3 phrases à un collègue :
1. Ce que fait ce projet
2. Quelles données il utilise
3. Quel est le flow technique (CSV → ? → ?)

*Si tu y arrives, tu es prêt(e) pour l'étape 2 — l'exploration en profondeur. 🔍*
