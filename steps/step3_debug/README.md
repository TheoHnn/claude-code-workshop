# 🐛 Étape 3 — Débugger & Refactoriser

> *"Tout bug finit par se trahir — à condition de savoir où chercher."*

**Durée : 20 minutes** | Commandes : `/compact`, `@fichier`, correction itérative

---

## 🗺️ Situation

Le pipeline est en panne. `python src/pipeline.py` plante. Le quartier général attend
ses rapports. Il y a **4 bugs** cachés dans `src/pipeline.py` — certains provoquent
des crashes évidents, d'autres sont silencieux et plus dangereux.

Ton rôle : les trouver et les corriger **un par un**, avec validation à chaque étape.

---

## 🎯 Missions

### Mission 1 — Audit complet du code 🔍

```
Audite @src/pipeline.py et liste tous les bugs que tu trouves :
- Leur localisation exacte (numéro de ligne / nom de fonction)
- Leur type (TypeError, ZeroDivisionError, logique, nommage...)
- Leur impact sur les résultats
- Leur niveau de sévérité
```

Claude doit trouver **au moins 4 problèmes**. Si il en trouve moins, relance avec :

```
Y a-t-il des bugs plus subtils, notamment dans la logique métier
du calcul haki_mastery_score et dans la réutilisation de variables ?
```

---

### Mission 2 — Correction itérative (un bug à la fois) 🔧

**Règle d'or : un bug = un fix = une validation.**

Pour chaque bug identifié :

1. Demande la correction ciblée :
   ```
   Corrige uniquement le bug de division par zéro dans compute_bounty_per_member().
   Ne touche à rien d'autre.
   ```

2. Inspecte le diff avant d'accepter :
   ```bash
   git diff src/pipeline.py
   ```

3. Valide que le fix est cohérent avec la logique du projet

4. Passe au bug suivant

---

### Mission 3 — Refactorisation de utils.py ✨

```
Refactorise @src/utils.py :
1. Ajoute des docstrings Google-style sur chaque fonction
2. Renomme les variables cryptiques (tmp, res, x) avec des noms explicites
3. Ajoute des type hints sur les signatures de fonctions
Ne change pas la logique métier, seulement la lisibilité.
```

---

### Mission 4 — Compresser la conversation avec `/compact` 🗜️

Après plusieurs échanges de debug, la conversation devient longue. Utilise :

```
/compact
```

Claude va résumer la session et continuer avec le contexte essentiel, sans perdre
le fil. C'est indispensable dans les longues sessions de travail.

---

### Mission 5 — Validation finale ✅

```bash
python src/pipeline.py
```

Le script doit s'exécuter **sans erreur** et afficher le rapport de menace.

---

## 💡 Tips

- 🗜️ `/compact` est essentiel dans les longues sessions — à utiliser dès que tu sens la conversation s'alourdir
- 🎯 Toujours **un bug à la fois** — jamais "corrige tout d'un coup" (risque de régression)
- 👁️ `git diff` avant d'accepter = bonne habitude à prendre systématiquement
- ⚠️ Les bugs silencieux (logique incorrecte) sont plus dangereux que les crashes
- ✂️ Si Claude propose une correction trop large, demande-lui de la restreindre

---

## 🔎 Les 4 bugs à trouver

*(Ne lis pas avant d'avoir fait l'audit !)*

<details>
<summary>👁️ Révéler après l'audit</summary>

1. ➗ **Division par zéro** dans `compute_bounty_per_member()` — un équipage dissous a `crew_size=0`
2. 🔤 **TypeError str + float** dans `compute_threat_index()` — `bounty_score` converti en string
3. 🔁 **Variable `df2` réutilisée** dans `compute_devil_fruit_rate()` — le merge écrase silencieusement `fruit_counts`
4. 📐 **Logique incorrecte** dans `compute_haki_mastery_score()` — division par `len(df)` au lieu de `crew_size * 3`

</details>

---

## ✅ Critère de succès

`python src/pipeline.py` s'exécute sans erreur et affiche le tableau de menace complet.
Le code de `utils.py` est lisible avec docstrings et type hints.

*Bugs éliminés. Il est temps de construire les modèles dbt. 🔨*
