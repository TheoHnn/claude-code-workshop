# 🚀 Étape 6 — Niveau Avancé *(Bonus)*

> *"Quand les bases sont solides, on peut construire quelque chose d'extraordinaire."*

**Durée : 10 minutes** | Niveau : avancé | Choisir **1 mission parmi 3**

---

## 🗺️ Situation

Tu as prouvé ta valeur au World Government Data Bureau. Il est temps de passer
dans la cour des grands : **hooks automatiques, MCP et agents autonomes**.

Choisis la mission qui correspond le mieux à ton intérêt. 👇

---

## 🅰️ Mission A — Hook de validation SQL

*Pour les amateurs de qualité de code et de standards d'équipe.*

```
Crée un hook Claude Code dans .claude/hooks/pre-tool-use.py
qui s'exécute avant chaque modification de fichier .sql et vérifie :

1. Pas de SELECT * dans les modèles marts (autorisé en staging uniquement)
2. Toutes les colonnes ont un alias explicite (AS nom_colonne)
3. Le fichier schema.yml correspondant existe dans le même dossier

Si une règle est violée :
- Le hook bloque la modification
- Explique quelle règle est violée et pourquoi
- Suggère comment la corriger

Format du hook : script Python qui lit le contenu du fichier depuis stdin
```

**🧪 Teste le hook** en essayant d'écrire un modèle avec `SELECT *` — il doit être bloqué.

---

## 🅱️ Mission B — Plugin DuckDB via la marketplace

*Pour les curieux des intégrations MCP.*

1. Dans Claude Code, accède à la marketplace :
   ```
   /marketplace
   ```
   Ou via les settings : `Ctrl+,` → MCP Servers

2. Installe le **DuckDB MCP** ou le **filesystem MCP**

3. Une fois installé, demande à Claude de requêter directement la base :
   ```
   Via le plugin DuckDB, liste les 5 équipages avec le plus haut
   devil_fruit_rate dans la base one_piece.duckdb
   ```

4. 🔍 Compare les résultats avec ce que retourne `dbt run`

---

## 🅲️ Mission C — Agent de surveillance des bounties

*Pour les développeurs qui veulent aller au bout de l'écosystème Anthropic.*

```
Crée un agent Python src/bounty_monitor_agent.py qui :

1. Utilise l'API Anthropic (claude-sonnet-4-6) en boucle de surveillance
2. Lit bounty_history.csv à chaque itération
3. Détecte les enregistrements avec bounty_amount > 1_000_000_000 Berries
4. Génère une alerte narrative pour chaque dépassement de seuil :
   "⚠️ ALERTE — [Nom] de l'équipage [Équipage] a atteint [montant] Berries !
    Incident : [reason]. Niveau de menace réévalué : CRITIQUE."
5. Peut être invoqué comme commande via /monitor-bounties
   (crée .claude/commands/monitor-bounties.md)

Variable d'environnement requise : ANTHROPIC_API_KEY (déjà injectée dans Codespace)
```

---

## 💡 Tips généraux

- 🪝 **Hooks** : fichiers Python dans `.claude/hooks/` — s'exécutent automatiquement
  sur les événements Claude Code (pre-tool-use, post-tool-use, etc.)
- 🔌 **MCP** : Model Context Protocol — étend Claude Code avec des connexions à des
  outils externes (bases de données, APIs, filesystems...)
- 🤖 **Agents** : combinent Claude Code + l'API Anthropic pour des workflows autonomes
- 🛡️ Les hooks sont parfaits pour **enforcer des standards d'équipe** sans intervention humaine
- 🛒 La marketplace MCP grandit vite — nouveaux plugins chaque semaine

---

## ✅ Critère de succès

Ta mission choisie fonctionne de bout en bout :
- 🅰️ **Mission A** : le hook bloque une modification avec `SELECT *`
- 🅱️ **Mission B** : Claude requête DuckDB via MCP et retourne des résultats corrects
- 🅲️ **Mission C** : l'agent génère une alerte narrative pour un bounty > 1 milliard

---

## 📚 Pour aller plus loin

- [Documentation Claude Code](https://docs.anthropic.com/claude-code)
- [API Anthropic SDK Python](https://github.com/anthropics/anthropic-sdk-python)
- [MCP Marketplace](https://www.anthropic.com/mcp)
- [dbt + DuckDB guide](https://docs.getdbt.com/docs/core/connect-data-platform/duckdb-setup)

---

*🎉 Félicitations — atelier terminé ! Bon retour dans le monde réel.*

*Atelier eXaltemps 2026 — eXalt Value* 🤖
