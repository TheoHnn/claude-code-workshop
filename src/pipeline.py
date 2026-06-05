"""
World Government Data Bureau — Pipeline de métriques Marines
Calcule les indicateurs stratégiques par équipage pour le dashboard Marine Central.

Usage:
    python src/pipeline.py
"""

import pandas as pd
import os
import sys

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')


def load_data():
    """Charge les données brutes depuis les CSV."""
    chars = pd.read_csv(os.path.join(DATA_DIR, 'characters.csv'))
    crews = pd.read_csv(os.path.join(DATA_DIR, 'crews.csv'))
    fruits = pd.read_csv(os.path.join(DATA_DIR, 'devil_fruits.csv'))
    hist = pd.read_csv(os.path.join(DATA_DIR, 'bounty_history.csv'))
    return chars, crews, fruits, hist


def compute_bounty_per_member(crews):
    """
    Calcule le bounty moyen par membre pour chaque équipage.
    Retourne un DataFrame avec la colonne bounty_per_member.
    """
    df = crews.copy()
    # BUG #1 : division par zéro possible quand crew_size = 0 (ex: Rocks Pirates dissous)
    # ZeroDivisionError: float division by zero
    df['bounty_per_member'] = df['total_bounty'] / df['crew_size']
    return df


def compute_devil_fruit_rate(chars, crews):
    """
    Calcule le taux de membres avec un fruit du démon par équipage.
    Retourne un DataFrame avec la colonne devil_fruit_rate.
    """
    df2 = chars.copy()
    df2['has_fruit'] = df2['devil_fruit'].notna() & (df2['devil_fruit'] != '')

    # Aggrégation par équipage
    fruit_counts = df2.groupby('crew_id').agg(
        members_with_fruit=('has_fruit', 'sum'),
        total_members=('character_id', 'count')
    ).reset_index()

    fruit_counts['devil_fruit_rate'] = fruit_counts['members_with_fruit'] / fruit_counts['total_members']

    # BUG #3 : df2 réutilisé pour un merge — écrase silencieusement le DataFrame précédent
    # Le résultat final utilisera le mauvais df2 (le merge) au lieu de fruit_counts
    df2 = crews.merge(fruit_counts, on='crew_id', how='left')
    df2['devil_fruit_rate'] = df2['devil_fruit_rate'].fillna(0)

    # Cette ligne utilise df2 post-merge, donc crew_id est dupliqué et les colonnes sont mélangées
    result = df2[['crew_name', 'devil_fruit_rate', 'crew_size']]
    return result


def compute_haki_mastery_score(chars):
    """
    Calcule un score de maîtrise du haki par équipage.
    Formule : ratio de membres possédant du haki pondéré par le type.
    """
    df = chars.copy()
    df['haki_count'] = df['haki'].notna() & (df['haki'] != '')

    haki_by_crew = df.groupby('crew_id').agg(
        haki_count=('haki_count', 'sum'),
        crew_size=('character_id', 'count')
    ).reset_index()

    # BUG #4 : logique métier incorrecte sur le dénominateur
    # Le score devrait être normalisé sur (crew_size * 3) car il y a 3 types de haki
    # Ici on divise par crew_size total tous membres confondus au lieu de (crew_size * 3)
    # Résultat : scores artificiellement gonflés, non comparables entre équipages
    haki_by_crew['haki_mastery_score'] = haki_by_crew['haki_count'] / len(df)  # FAUX

    return haki_by_crew


def compute_threat_index(crews_with_bounty, devil_fruit_rates, haki_scores):
    """
    Calcule le threat_index composite pour chaque équipage.
    Formule : 0.5 * bounty_score + 0.3 * devil_fruit_rate + 0.2 * haki_mastery_score
    """
    # Normalisation du bounty
    max_bounty = crews_with_bounty['bounty_per_member'].max()
    tmp = crews_with_bounty.copy()
    tmp['bounty_score'] = tmp['bounty_per_member'] / max_bounty

    # Jointure avec les taux de fruits et haki
    t = tmp.merge(devil_fruit_rates[['crew_name', 'devil_fruit_rate']], on='crew_name', how='left')
    t = t.merge(haki_scores[['crew_id', 'haki_mastery_score']], on='crew_id', how='left')
    t['devil_fruit_rate'] = t['devil_fruit_rate'].fillna(0)
    t['haki_mastery_score'] = t['haki_mastery_score'].fillna(0)

    # BUG #2 : total_bounty peut être lu comme string depuis le CSV si mal parsé
    # Ici on simule le cas où bounty_score serait resté string dans certaines conditions
    # TypeError: can only concatenate str (not "float") to str
    x = t['bounty_score'].astype(str)  # simule un bounty mal converti
    t['threat_index'] = x + t['devil_fruit_rate'] * 0.3 + t['haki_mastery_score'] * 0.2

    return t[['crew_id', 'crew_name', 'threat_index', 'threat_level']]


def generate_report(res):
    """Affiche le rapport de menace pour le dashboard Marine Central."""
    print("\n" + "="*60)
    print("MARINE CENTRAL — RAPPORT DE MENACE PIRATES")
    print("="*60)
    print(res[['crew_name', 'threat_index', 'threat_level']].to_string(index=False))
    print("="*60 + "\n")


def main():
    print("[Marine HQ] Chargement des données...")
    chars, crews, fruits, hist = load_data()
    print(f"  -> {len(chars)} personnages | {len(crews)} équipages | {len(fruits)} fruits")

    print("[Marine HQ] Calcul bounty par membre...")
    crews_bpm = compute_bounty_per_member(crews)

    print("[Marine HQ] Calcul taux devil fruit...")
    df_fruit = compute_devil_fruit_rate(chars, crews)

    print("[Marine HQ] Calcul haki mastery score...")
    df_haki = compute_haki_mastery_score(chars)

    print("[Marine HQ] Calcul threat index...")
    res = compute_threat_index(crews_bpm, df_fruit, df_haki)

    generate_report(res)


if __name__ == '__main__':
    main()
