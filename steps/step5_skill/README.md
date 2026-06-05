# ⚡ Étape 5 — Skills Claude Code

> *"Les meilleurs outils sont ceux que tu crées toi-même et que tu partages à ton équipe."*

**Durée : 15 minutes** | Commandes : création de skill, `/data-quality`, `/bounty-report`

---

## 🗺️ Situation

Tu maîtrises maintenant Claude Code pour explorer, débugger et écrire du SQL.
Il est temps de passer au niveau supérieur : **créer tes propres commandes réutilisables**.

Les skills Claude Code sont des fichiers markdown dans `.claude/commands/` qui
deviennent des commandes `/nom-du-skill` disponibles pour toute l'équipe.

---

## 🎯 Missions

### Mission 1 — Créer le skill `/data-quality` 🔍

```
Crée un skill Claude Code dans .claude/commands/data-quality.md qui, quand on tape
/data-quality, effectue automatiquement une analyse de qualité des données :

1. Analyse des nulls et doublons dans tous les CSV de data/raw/
2. Vérification de la cohérence des clés étrangères :
   - character_id dans bounty_history.csv doit exister dans characters.csv
   - current_owner_id dans devil_fruits.csv doit exister dans characters.csv
   - crew_id dans characters.csv doit exister dans crews.csv
3. Retourne un rapport structuré avec emoji ✅ / ⚠️ / ❌

Format du rapport attendu :
## Data Quality Report — World Government Data Bureau
### characters.csv ✅
### crews.csv ⚠️ (détail du problème)
### Cohérence FK ✅
```

---

### Mission 2 — Tester le skill 🧪

Lance le skill :

```
/data-quality
```

Observe le résultat. Est-il utile ? Complet ? Manque-t-il quelque chose ?

---

### Mission 3 — Améliorer le skill avec une règle métier 📏

```
Améliore le skill /data-quality en ajoutant une vérification métier :
"Un captain doit avoir le bounty le plus élevé de son équipage"

Si cette règle est violée pour un équipage, afficher une alerte ⚠️ avec :
- Le nom de l'équipage
- Le bounty du captain
- Le bounty du membre le plus élevé (et son nom)
```

---

### Mission 4 — Créer le skill `/bounty-report` 📊

```
Crée un second skill .claude/commands/bounty-report.md qui génère un résumé markdown
des top bounties par région maritime :

- Un tableau par sea_region (East Blue, Grand Line, New World...)
- Top 3 pirates par région avec bounty formaté en Berries
- Total des bounties par région
- Région la plus dangereuse mise en évidence 🏆
```

Teste-le avec `/bounty-report`.

---

## 📖 Structure d'un skill Claude Code

Un skill est un fichier markdown simple :

```markdown
# Nom du skill

Description de ce que fait le skill.

## Contexte
Projet : World Government Data Bureau
Données : data/raw/*.csv

## Instructions
1. Étape 1...
2. Étape 2...

## Format de sortie
[Description du format attendu]
```

C'est tout. Pas de code, pas de configuration — juste du texte qui guide Claude. ✨

---

## 💡 Tips

- 📝 Les skills sont des fichiers markdown dans `.claude/commands/` — c'est du **texte pur**
- 🎯 Un bon skill décrit : le contexte, les étapes, et le format de sortie attendu
- 👥 Tu peux **versionner tes skills dans Git** et les partager à toute l'équipe
- 🔗 Les skills peuvent référencer des `@fichiers` dans leurs instructions
- 📐 Plus le skill est précis dans son format de sortie, plus le résultat est consistant

---

## ✅ Critère de succès

- ✅ `/data-quality` retourne un rapport structuré avec ✅/⚠️/❌
- 📏 `/data-quality` détecte la règle métier captain / bounty
- 📊 `/bounty-report` génère un résumé lisible par région maritime

*Skills créés. Direction le niveau avancé ! 🚀*
