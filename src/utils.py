import pandas as pd


def format_bounty(amount):
    if amount is None:
        return "Unknown"
    try:
        n = int(amount)
    except (ValueError, TypeError):
        return str(amount)
    return f"{n:,} Berries".replace(",", ".")


def get_top_bounties(df, n):
    tmp = df.copy()
    tmp['bounty'] = pd.to_numeric(tmp['bounty'], errors='coerce')
    tmp = tmp.dropna(subset=['bounty'])
    res = tmp.nlargest(n, 'bounty')[['name', 'bounty', 'crew_id']]
    return res


def classify_threat(threat_index):
    x = float(threat_index)
    if x < 0.25:
        return "Low"
    elif x < 0.5:
        return "Medium"
    elif x < 0.75:
        return "High"
    else:
        return "Critical"


def filter_by_sea(df, sea):
    return df[df['sea_region'] == sea].copy()
