#!/usr/bin/env python3
"""
SQL Linter Hook — World Government Data Bureau
Exécuté avant chaque écriture de fichier par Claude Code.

Bloque les modifications de fichiers .sql qui violent les conventions du projet :
  1. Pas de SELECT * dans les modèles marts (autorisé en staging)
  2. Toutes les colonnes calculées doivent avoir un alias explicite (AS nom)
  3. Les divisions doivent être protégées par NULLIF()
  4. Les mots-clés SQL doivent être en MAJUSCULES

Format du payload stdin (JSON) :
  {
    "tool_name": "Write" | "Edit" | ...,
    "tool_input": {
      "file_path": "...",
      "content": "..."   (Write)
      "new_string": "..." (Edit)
    }
  }

Codes de sortie :
  0  → hook OK, Claude Code continue
  2  → hook bloque la modification (message sur stderr)
"""

import json
import re
import sys
from pathlib import Path


# ── Helpers ──────────────────────────────────────────────────────────────────

def extract_sql_content(payload: dict) -> tuple[str | None, str | None]:
    """Retourne (file_path, sql_content) si le fichier ciblé est un .sql, sinon (None, None)."""
    tool = payload.get("tool_name", "")
    inp = payload.get("tool_input", {})

    file_path = inp.get("file_path", "")
    if not file_path.endswith(".sql"):
        return None, None

    if tool == "Write":
        return file_path, inp.get("content", "")
    elif tool == "Edit":
        # Pour Edit, on valide uniquement le nouveau contenu inséré
        return file_path, inp.get("new_string", "")
    else:
        return None, None


def is_mart_model(file_path: str) -> bool:
    """True si le fichier est dans le dossier marts/."""
    return "/marts/" in file_path.replace("\\", "/")


def is_staging_model(file_path: str) -> bool:
    """True si le fichier est dans le dossier staging/."""
    return "/staging/" in file_path.replace("\\", "/")


def strip_comments(sql: str) -> str:
    """Supprime les commentaires SQL (-- ligne et /* bloc */) pour éviter les faux positifs."""
    sql = re.sub(r"--[^\n]*", "", sql)
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL)
    return sql


# ── Règles de lint ───────────────────────────────────────────────────────────

def check_select_star(sql: str, file_path: str) -> list[str]:
    """
    Règle 1 : Pas de SELECT * dans les modèles marts.
    SELECT * est autorisé :
      - dans staging/
      - dans les CTEs internes (ex: SELECT * FROM {{ ref(...) }})
      - dans le SELECT final d'une CTE (pas le SELECT final du modèle)
    On bloque uniquement le SELECT * en position finale dans les marts.
    """
    violations = []
    if not is_mart_model(file_path):
        return violations

    clean = strip_comments(sql)

    # Cherche les occurrences de SELECT * qui ne sont pas dans une CTE intermédiaire
    # Heuristique : si SELECT * FROM apparaît en dehors d'un bloc WITH ... AS (...)
    # et que c'est le SELECT final du fichier.
    lines = sql.splitlines()
    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        if re.search(r"\bSELECT\s+\*", stripped, re.IGNORECASE):
            # Autorisé si c'est dans une CTE (ligne précédée par AS ( ou pas le dernier SELECT)
            # Heuristique simple : SELECT * FROM ref(...) est un pattern courant dans les CTEs d'entrée
            if re.search(r"SELECT\s+\*\s+FROM\s+\{\{", stripped, re.IGNORECASE):
                continue  # CTE d'alimentation depuis ref() → autorisé
            violations.append(
                f"  ❌ Ligne {i} : SELECT * interdit dans les modèles marts.\n"
                f"     → Listez explicitement chaque colonne avec un alias : SELECT col AS alias"
            )

    return violations


def check_missing_aliases(sql: str) -> list[str]:
    """
    Règle 2 : Les expressions calculées doivent avoir un alias AS.
    Détecte : SUM(...), COUNT(...), AVG(...), ROUND(...), CAST(...), CASE WHEN ... END
    sans AS suivant.
    """
    violations = []
    clean = strip_comments(sql)
    lines = clean.splitlines()

    # Pattern : agrégat ou expression sans AS à la fin (avant virgule ou FROM ou ORDER)
    agg_pattern = re.compile(
        r"\b(SUM|COUNT|AVG|MIN|MAX|ROUND|CAST|COALESCE|NULLIF|DATE_TRUNC|EXTRACT)\s*\([^)]*\)"
        r"(?!\s+AS\b)",
        re.IGNORECASE
    )
    case_pattern = re.compile(
        r"\bEND\b(?!\s+AS\b)",
        re.IGNORECASE
    )

    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        # Ignorer les lignes de JOIN, WHERE, HAVING (pas des projections)
        if re.match(r"(FROM|JOIN|WHERE|HAVING|GROUP|ORDER|LIMIT)\b", stripped, re.IGNORECASE):
            continue
        if agg_pattern.search(stripped):
            violations.append(
                f"  ⚠️  Ligne {i} : Expression calculée sans alias AS détectée.\n"
                f"     → Ajoutez : SUM(...) AS nom_colonne\n"
                f"     Extrait : {stripped[:80]}"
            )
        elif case_pattern.search(stripped) and "CASE" in stripped.upper():
            violations.append(
                f"  ⚠️  Ligne {i} : Expression CASE WHEN ... END sans alias AS.\n"
                f"     → Ajoutez : CASE WHEN ... END AS nom_colonne\n"
                f"     Extrait : {stripped[:80]}"
            )

    return violations


def check_division_safety(sql: str) -> list[str]:
    """
    Règle 3 : Les divisions doivent être protégées contre le zéro.
    Détecte : expr / col sans NULLIF() ou sans dénominateur littéral sûr.
    """
    violations = []
    clean = strip_comments(sql)
    lines = clean.splitlines()

    # Cherche / suivi d'un identifiant (pas d'un littéral numérique)
    div_pattern = re.compile(r"/\s*(?!NULLIF\b)([a-zA-Z_]\w*)", re.IGNORECASE)

    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        if re.match(r"(FROM|JOIN|WHERE|--)", stripped, re.IGNORECASE):
            continue
        match = div_pattern.search(stripped)
        if match:
            denom = match.group(1)
            violations.append(
                f"  ⚠️  Ligne {i} : Division par `{denom}` sans protection NULLIF().\n"
                f"     → Remplacez par : / NULLIF({denom}, 0)\n"
                f"     Extrait : {stripped[:80]}"
            )

    return violations


def check_sql_case(sql: str) -> list[str]:
    """
    Règle 4 : Les mots-clés SQL doivent être en MAJUSCULES.
    Vérifie les mots-clés les plus courants en début de ligne ou après espace.
    """
    violations = []
    keywords = ["select", "from", "where", "join", "left join", "inner join",
                "group by", "order by", "having", "limit", "with", "union",
                "insert", "update", "delete", "create", "drop"]
    lines = sql.splitlines()

    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        for kw in keywords:
            # Cherche le mot-clé en minuscule exact (pas déjà en majuscule)
            pattern = r"\b" + re.escape(kw) + r"\b"
            if re.search(pattern, stripped) and not re.search(pattern.upper(), stripped):
                violations.append(
                    f"  ⚠️  Ligne {i} : Mot-clé `{kw}` doit être en MAJUSCULES → `{kw.upper()}`\n"
                    f"     Extrait : {stripped[:80]}"
                )
                break  # une seule violation par ligne pour ce check

    return violations


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        # Payload invalide → on laisse passer (hook ne doit pas bloquer sur erreur interne)
        sys.exit(0)

    file_path, sql_content = extract_sql_content(payload)
    if not sql_content:
        sys.exit(0)  # Pas un fichier SQL → rien à vérifier

    model_name = Path(file_path).name
    errors = []    # bloquants → exit 2
    warnings = []  # avertissements → exit 0 mais message

    # Règle 1 — SELECT * dans marts (bloquant)
    star_violations = check_select_star(sql_content, file_path)
    errors.extend(star_violations)

    # Règle 2 — Alias manquants (avertissement)
    alias_violations = check_missing_aliases(sql_content)
    warnings.extend(alias_violations)

    # Règle 3 — Division non protégée (avertissement)
    div_violations = check_division_safety(sql_content)
    warnings.extend(div_violations)

    # Règle 4 — Mots-clés en minuscule (avertissement)
    case_violations = check_sql_case(sql_content)
    warnings.extend(case_violations)

    if not errors and not warnings:
        sys.exit(0)

    # Affichage du rapport
    report_lines = [f"\n🛡️  SQL Linter — {model_name}"]

    if errors:
        report_lines.append("\n🔴 ERREURS BLOQUANTES :")
        report_lines.extend(errors)

    if warnings:
        report_lines.append("\n🟡 AVERTISSEMENTS :")
        report_lines.extend(warnings)

    if errors:
        report_lines.append(
            "\n❌ Modification bloquée. Corrigez les erreurs ci-dessus avant de continuer.\n"
        )
        print("\n".join(report_lines), file=sys.stderr)
        sys.exit(2)
    else:
        report_lines.append(
            "\n✅ Aucune erreur bloquante. Les avertissements ci-dessus sont des suggestions.\n"
        )
        print("\n".join(report_lines), file=sys.stderr)
        sys.exit(0)


if __name__ == "__main__":
    main()
