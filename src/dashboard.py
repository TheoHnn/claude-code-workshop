"""
World Government Data Bureau — Dashboard
Interface de navigation des données pirates One Piece.
Lancer avec : streamlit run src/dashboard.py
"""

import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

# ── Config ─────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="World Government Data Bureau",
    page_icon="🏴‍☠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Thème One Piece ─────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
/* ── Global ── */
[data-testid="stAppViewContainer"] { background: #0d1117; }
[data-testid="stSidebar"] { background: #161b22; border-right: 1px solid #F39C12; }
h1, h2, h3, h4 { color: #F39C12 !important; }
p, li, label { color: #c9d1d9; }

/* ── Cards ── */
.card {
    background: linear-gradient(145deg, #161b22, #1c2333);
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 1rem;
    margin-bottom: 0.75rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: #F39C12; }
.card-avatar {
    width: 72px; height: 72px;
    border-radius: 50%;
    border: 2px solid #F39C12;
    object-fit: cover;
    display: block;
    margin: 0 auto 8px;
}
.card-name { color: #F39C12; font-weight: bold; font-size: 0.95rem; text-align: center; margin: 0; }
.card-sub  { color: #8b949e; font-size: 0.75rem; text-align: center; margin: 2px 0; }
.card-bounty { color: #E74C3C; font-weight: bold; font-size: 0.85rem; text-align: center; }

/* ── Badges ── */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: bold;
    margin: 2px;
}
.badge-critical { background:#E74C3C; color:white; }
.badge-high     { background:#E67E22; color:white; }
.badge-medium   { background:#F1C40F; color:#111;  }
.badge-low      { background:#2ECC71; color:white; }
.badge-paramecia{ background:#3498DB; color:white; }
.badge-zoan     { background:#27AE60; color:white; }
.badge-logia    { background:#9B59B6; color:white; }
.badge-mythical { background:#E91E63; color:white; }

/* ── Crew card ── */
.crew-card {
    background: linear-gradient(145deg, #161b22, #1c2333);
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 1.2rem;
    margin-bottom: 1rem;
}
.crew-card:hover { border-color: #F39C12; }

/* ── Plotly overrides ── */
.js-plotly-plot .plotly .bg { fill: transparent !important; }
</style>
""",
    unsafe_allow_html=True,
)

# ── Données ─────────────────────────────────────────────────────────────────────
BASE = Path(__file__).parent.parent / "data" / "raw"

ONE_PIECE_LOGO = (
    "https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/One_Piece_Logo.svg/799px-One_Piece_Logo.svg.png"
)

# Images officielles pour les personnages principaux (Fandom CDN)
CHARACTER_IMAGES: dict[str, str] = {
    "Monkey D. Luffy":           "https://static.wikia.nocookie.net/onepiece/images/6/6d/Monkey_D._Luffy_Anime_Post_Timeskip_Infobox.png",
    "Roronoa Zoro":              "https://static.wikia.nocookie.net/onepiece/images/1/15/Roronoa_Zoro_Anime_Post_Timeskip_Infobox.png",
    "Nami":                      "https://static.wikia.nocookie.net/onepiece/images/1/1c/Nami_Anime_Post_Timeskip_Infobox.png",
    "Usopp":                     "https://static.wikia.nocookie.net/onepiece/images/0/03/Usopp_Anime_Post_Timeskip_Infobox.png",
    "Vinsmoke Sanji":            "https://static.wikia.nocookie.net/onepiece/images/b/b0/Vinsmoke_Sanji_Anime_Post_Timeskip_Infobox.png",
    "Tony Tony Chopper":         "https://static.wikia.nocookie.net/onepiece/images/4/47/Tony_Tony_Chopper_Anime_Post_Timeskip_Infobox.png",
    "Nico Robin":                "https://static.wikia.nocookie.net/onepiece/images/9/9e/Nico_Robin_Anime_Post_Timeskip_Infobox.png",
    "Franky":                    "https://static.wikia.nocookie.net/onepiece/images/f/f3/Franky_Anime_Post_Timeskip_Infobox.png",
    "Brook":                     "https://static.wikia.nocookie.net/onepiece/images/2/2a/Brook_Anime_Post_Timeskip_Infobox.png",
    "Jinbe":                     "https://static.wikia.nocookie.net/onepiece/images/3/3d/Jinbe_Anime_Post_Timeskip_Infobox.png",
    "Shanks":                    "https://static.wikia.nocookie.net/onepiece/images/e/e4/Shanks_Anime_Post_Timeskip_Infobox.png",
    "Marshall D. Teach":         "https://static.wikia.nocookie.net/onepiece/images/5/56/Marshall_D._Teach_Anime_Infobox.png",
    "Trafalgar D. Water Law":    "https://static.wikia.nocookie.net/onepiece/images/4/4f/Trafalgar_D._Water_Law_Anime_Post_Timeskip_Infobox.png",
    "Eustass Kid":               "https://static.wikia.nocookie.net/onepiece/images/b/b8/Eustass_Kid_Anime_Post_Timeskip_Infobox.png",
    "Donquixote Doflamingo":     "https://static.wikia.nocookie.net/onepiece/images/b/b1/Donquixote_Doflamingo_Anime_Infobox.png",
    "Charlotte Linlin":          "https://static.wikia.nocookie.net/onepiece/images/d/d9/Charlotte_Linlin_Anime_Infobox.png",
    "Kaido":                     "https://static.wikia.nocookie.net/onepiece/images/b/b1/Kaido_Anime_Infobox.png",
    "Edward Newgate":            "https://static.wikia.nocookie.net/onepiece/images/b/bf/Edward_Newgate_Anime_Infobox.png",
    "Portgas D. Ace":            "https://static.wikia.nocookie.net/onepiece/images/2/2e/Portgas_D._Ace_Anime_Post_Timeskip_Infobox.png",
    "Sabo":                      "https://static.wikia.nocookie.net/onepiece/images/a/a4/Sabo_Anime_Post_Timeskip_Infobox.png",
    "Monkey D. Dragon":          "https://static.wikia.nocookie.net/onepiece/images/1/1b/Monkey_D._Dragon_Anime_Infobox.png",
    "Rob Lucci":                 "https://static.wikia.nocookie.net/onepiece/images/5/52/Rob_Lucci_Anime_Post_Timeskip_Infobox.png",
    "Dracule Mihawk":            "https://static.wikia.nocookie.net/onepiece/images/7/7a/Dracule_Mihawk_Anime_Post_Timeskip_Infobox.png",
}


def avatar(name: str, size: int = 72) -> str:
    """URL d'avatar : image officielle si dispo, sinon DiceBear anime."""
    if name in CHARACTER_IMAGES:
        return CHARACTER_IMAGES[name]
    seed = name.replace(" ", "+").replace(".", "")
    return (
        f"https://api.dicebear.com/7.x/lorelei/svg"
        f"?seed={seed}&backgroundColor=1c2333&radius=50&size={size}"
    )


@st.cache_data
def load_data():
    chars   = pd.read_csv(BASE / "characters.csv")
    crews   = pd.read_csv(BASE / "crews.csv")
    fruits  = pd.read_csv(BASE / "devil_fruits.csv")
    history = pd.read_csv(BASE / "bounty_history.csv", parse_dates=["date"])

    chars_full = chars.merge(
        crews[["crew_id", "crew_name", "threat_level", "sea_region"]], on="crew_id", how="left"
    )
    fruits_full = fruits.merge(
        chars[["character_id", "name"]].rename(
            columns={"character_id": "current_owner_id", "name": "owner_name"}
        ),
        on="current_owner_id", how="left",
    )
    hist_full = history.merge(chars[["character_id", "name", "crew_id"]], on="character_id", how="left")
    hist_full = hist_full.merge(crews[["crew_id", "crew_name"]], on="crew_id", how="left")
    return chars, chars_full, crews, fruits, fruits_full, hist_full


def fmt_bounty(b) -> str:
    if pd.isna(b) or b == 0:
        return "—"
    b = int(b)
    if b >= 1_000_000_000:
        return f"{b/1_000_000_000:.2f} Md฿"
    if b >= 1_000_000:
        return f"{b/1_000_000:.0f} M฿"
    if b >= 1_000:
        return f"{b/1_000:.0f} K฿"
    return f"{b} ฿"


THREAT_COLORS = {"Critical": "#E74C3C", "High": "#E67E22", "Medium": "#F1C40F", "Low": "#2ECC71"}
FRUIT_COLORS  = {"Paramecia": "#3498DB", "Zoan": "#27AE60", "Logia": "#9B59B6", "Mythical Zoan": "#E91E63"}

PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="#c9d1d9",
    margin=dict(t=40, b=20, l=20, r=20),
)

# ── Chargement ──────────────────────────────────────────────────────────────────
chars, chars_full, crews, fruits, fruits_full, hist_full = load_data()

# ── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image(ONE_PIECE_LOGO, use_container_width=True)
    st.markdown("---")
    st.markdown("### 🏛️ World Government\n*Data Bureau — Grand Line*")
    st.markdown("---")
    page = st.radio(
        "Navigation",
        ["🏠 Accueil", "🏴‍☠️ Personnages", "⚓ Équipages", "🍎 Fruits du Démon", "📈 Bounty History"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("Atelier eXaltemps 2026 — eXalt Value")

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE : ACCUEIL
# ═══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Accueil":
    col_logo, col_title = st.columns([1, 3])
    with col_logo:
        st.image(ONE_PIECE_LOGO, use_container_width=True)
    with col_title:
        st.title("World Government Data Bureau")
        st.markdown(
            "*Surveillance des pirates — Grand Line Intelligence System*\n\n"
            "Tableau de bord analytique des menaces pirate recensées par l'Amirauté."
        )

    st.markdown("---")

    # KPIs
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("🏴‍☠️ Personnages",  len(chars))
    k2.metric("⚓ Équipages",      len(crews))
    k3.metric("🍎 Fruits recensés", len(fruits))
    k4.metric("✨ Fruits éveillés", int(fruits["is_awakened"].sum()))
    k5.metric("💰 Prime record",   fmt_bounty(chars["bounty"].max()))

    st.markdown("---")

    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("🗺️ Niveau de menace par région")
        rt = crews.groupby(["sea_region", "threat_level"]).size().reset_index(name="n")
        fig = px.bar(
            rt, x="sea_region", y="n", color="threat_level",
            color_discrete_map=THREAT_COLORS,
            labels={"sea_region": "", "n": "Équipages", "threat_level": "Menace"},
            category_orders={"threat_level": ["Critical", "High", "Medium", "Low"]},
        )
        fig.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        st.subheader("💰 Top 10 primes individuelles")
        top10 = chars.nlargest(10, "bounty").merge(crews[["crew_id","crew_name"]], on="crew_id", how="left")
        top10["label"] = top10["bounty"].apply(fmt_bounty)
        fig2 = px.bar(
            top10, x="bounty", y="name", orientation="h",
            color="bounty", color_continuous_scale=["#F39C12","#C0392B"],
            text="label",
            labels={"bounty": "Prime (฿)", "name": ""},
        )
        fig2.update_traces(textposition="inside", textfont_color="white")
        fig2.update_layout(**PLOTLY_LAYOUT, showlegend=False, coloraxis_showscale=False,
                           yaxis={"autorange": "reversed"})
        st.plotly_chart(fig2, use_container_width=True)

    # Répartition haki
    st.markdown("---")
    st.subheader("⚡ Maîtrise du Haki par équipage")
    haki_df = chars_full[chars_full["haki"].notna() & (chars_full["haki"] != "")]
    haki_crew = haki_df.groupby("crew_name").size().reset_index(name="haki_users").sort_values("haki_users", ascending=False)
    fig3 = px.bar(
        haki_crew, x="crew_name", y="haki_users",
        color="haki_users", color_continuous_scale=["#3498DB","#9B59B6"],
        labels={"crew_name": "", "haki_users": "Utilisateurs Haki"},
    )
    fig3.update_layout(**PLOTLY_LAYOUT, coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE : PERSONNAGES
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🏴‍☠️ Personnages":
    st.title("🏴‍☠️ Fichiers Personnages")

    # Filtres
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        search = st.text_input("🔍 Nom", placeholder="Luffy...")
    with c2:
        crew_f = st.selectbox("⚓ Équipage", ["Tous"] + sorted(crews["crew_name"].tolist()))
    with c3:
        role_f = st.selectbox("🎭 Rôle", ["Tous"] + sorted(chars["role"].dropna().unique()))
    with c4:
        alive_f = st.selectbox("💀 Statut", ["Tous", "Vivant ✅", "Décédé 💀"])

    c5, c6 = st.columns(2)
    with c5:
        fruit_f = st.selectbox("🍎 Fruit du démon", ["Tous", "Avec fruit", "Sans fruit"])
    with c6:
        haki_f = st.selectbox("⚡ Haki", ["Tous", "Avec haki", "Sans haki"])

    df = chars_full.copy()
    if search:
        df = df[df["name"].str.contains(search, case=False, na=False)]
    if crew_f != "Tous":
        df = df[df["crew_name"] == crew_f]
    if role_f != "Tous":
        df = df[df["role"] == role_f]
    if alive_f == "Vivant ✅":
        df = df[df["is_alive"] == True]
    elif alive_f == "Décédé 💀":
        df = df[df["is_alive"] == False]
    if fruit_f == "Avec fruit":
        df = df[df["devil_fruit"].notna() & (df["devil_fruit"] != "")]
    elif fruit_f == "Sans fruit":
        df = df[df["devil_fruit"].isna() | (df["devil_fruit"] == "")]
    if haki_f == "Avec haki":
        df = df[df["haki"].notna() & (df["haki"] != "")]
    elif haki_f == "Sans haki":
        df = df[df["haki"].isna() | (df["haki"] == "")]

    st.caption(f"*{len(df)} personnage(s) trouvé(s)*")
    st.markdown("---")

    COLS = 4
    for row_start in range(0, len(df), COLS):
        row_df = df.iloc[row_start : row_start + COLS]
        cols = st.columns(COLS)
        for col, (_, ch) in zip(cols, row_df.iterrows()):
            with col:
                alive_icon = "✅" if ch.get("is_alive") else "💀"
                fruit_txt  = ch["devil_fruit_type"] if pd.notna(ch.get("devil_fruit_type")) else "—"
                haki_txt   = ch["haki"] if pd.notna(ch.get("haki")) and ch["haki"] != "" else "—"
                fruit_cls  = f"badge-{fruit_txt.lower().split()[0]}" if fruit_txt != "—" else "badge-low"

                st.markdown(
                    f"""
<div class="card">
  <img class="card-avatar" src="{avatar(ch['name'])}" alt="{ch['name']}"/>
  <p class="card-name">{alive_icon} {ch['name']}</p>
  <p class="card-sub">{ch.get('role','').capitalize()} — {ch.get('crew_name','?')}</p>
  <p class="card-bounty">💰 {fmt_bounty(ch['bounty'])}</p>
  <p style="text-align:center; margin:4px 0">
    {"<span class='badge badge-" + fruit_cls.split("-",1)[1] + "'>🍎 " + fruit_txt + "</span>" if fruit_txt != "—" else ""}
  </p>
  <p class="card-sub" style="font-size:0.7rem">⚡ {haki_txt}</p>
</div>""",
                    unsafe_allow_html=True,
                )

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE : ÉQUIPAGES
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "⚓ Équipages":
    st.title("⚓ Équipages Pirates")

    c1, c2 = st.columns(2)
    with c1:
        region_f = st.selectbox("🗺️ Région maritime", ["Toutes"] + sorted(crews["sea_region"].unique()))
    with c2:
        threat_f = st.selectbox("⚠️ Niveau de menace", ["Tous", "Critical", "High", "Medium", "Low"])

    df_c = crews.copy()
    if region_f != "Toutes":
        df_c = df_c[df_c["sea_region"] == region_f]
    if threat_f != "Tous":
        df_c = df_c[df_c["threat_level"] == threat_f]

    # Bubble chart bounty vs taille
    st.subheader("📊 Vue d'ensemble")
    bubble = df_c[df_c["crew_size"] > 0].copy()
    bubble["bounty_B"] = bubble["total_bounty"] / 1e9
    fig_b = px.scatter(
        bubble, x="crew_size", y="bounty_B", color="threat_level",
        color_discrete_map=THREAT_COLORS,
        size="bounty_B", size_max=50,
        hover_name="crew_name", text="crew_name",
        labels={"crew_size": "Membres", "bounty_B": "Primes totales (Md฿)", "threat_level": "Menace"},
    )
    fig_b.update_traces(textposition="top center", textfont_size=9)
    fig_b.update_layout(**PLOTLY_LAYOUT)
    st.plotly_chart(fig_b, use_container_width=True)

    st.markdown(f"---\n*{len(df_c)} équipage(s)*")

    for _, crew in df_c.sort_values("total_bounty", ascending=False).iterrows():
        tc = THREAT_COLORS.get(crew["threat_level"], "#888")
        badge_cls = f"badge-{crew['threat_level'].lower()}"
        dissolved = crew["crew_size"] == 0

        st.markdown(
            f"""
<div class="crew-card">
  <div style="display:flex; align-items:center; gap:1rem">
    <img src="{avatar(crew['crew_name'])}"
         style="width:64px;height:64px;border-radius:50%;border:2px solid {tc};object-fit:cover;flex-shrink:0"/>
    <div style="flex:1">
      <h4 style="margin:0;color:#F39C12">{crew['crew_name']}</h4>
      <p style="margin:2px 0;color:#8b949e;font-size:0.85rem">
        👑 {crew['captain_name']} &nbsp;|&nbsp; ⛵ {crew['ship_name']} &nbsp;|&nbsp; 🗺️ {crew['sea_region']}
      </p>
      <p style="margin:2px 0;color:#8b949e;font-size:0.8rem">🎬 {crew['first_appearance_arc']}</p>
    </div>
    <div style="text-align:right">
      <span class="badge {badge_cls}">⚠️ {crew['threat_level']}</span><br/>
      <span style="color:#F39C12;font-weight:bold;font-size:1.1rem">{fmt_bounty(crew['total_bounty'])}</span><br/>
      <span style="color:#8b949e;font-size:0.8rem">{'💀 Dissous' if dissolved else f"👥 {int(crew['crew_size'])} membres"}</span>
    </div>
  </div>
</div>""",
            unsafe_allow_html=True,
        )

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE : FRUITS DU DÉMON
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "🍎 Fruits du Démon":
    st.title("🍎 Catalogue des Fruits du Démon")

    c1, c2 = st.columns(2)
    with c1:
        type_f = st.selectbox("Type", ["Tous"] + sorted(fruits["fruit_type"].dropna().unique()))
    with c2:
        awake_f = st.selectbox("État", ["Tous", "✨ Éveillé", "Normal"])

    df_f = fruits_full.copy()
    if type_f != "Tous":
        df_f = df_f[df_f["fruit_type"] == type_f]
    if awake_f == "✨ Éveillé":
        df_f = df_f[df_f["is_awakened"] == True]
    elif awake_f == "Normal":
        df_f = df_f[df_f["is_awakened"] == False]

    # Graphiques synthèse
    col_pie, col_awk = st.columns(2)
    with col_pie:
        tc = fruits["fruit_type"].value_counts().reset_index()
        tc.columns = ["type", "n"]
        fig = px.pie(tc, values="n", names="type", color="type",
                     color_discrete_map=FRUIT_COLORS, hole=0.45,
                     title="Répartition par type")
        fig.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig, use_container_width=True)

    with col_awk:
        aw = fruits["is_awakened"].value_counts().reset_index()
        aw["label"] = aw["is_awakened"].map({True: "✨ Éveillé", False: "Normal"})
        fig2 = px.bar(aw, x="label", y="count",
                      color="label", color_discrete_sequence=["#F39C12","#3498DB"],
                      title="Fruits éveillés",
                      labels={"label":"","count":"Nombre"})
        fig2.update_layout(**PLOTLY_LAYOUT, showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown(f"---\n*{len(df_f)} fruit(s)*")

    COLS = 3
    for row_start in range(0, len(df_f), COLS):
        row_df = df_f.iloc[row_start : row_start + COLS]
        cols = st.columns(COLS)
        for col, (_, fr) in zip(cols, row_df.iterrows()):
            with col:
                tc = FRUIT_COLORS.get(fr["fruit_type"], "#888")
                owner = fr.get("owner_name", None)
                owner_txt = f"👤 {owner}" if pd.notna(owner) else "👤 Sans propriétaire"
                desc = str(fr.get("power_description", ""))
                desc_short = desc[:110] + "…" if len(desc) > 110 else desc
                awakened_badge = "<span class='badge badge-critical'>✨ Éveillé</span>" if fr.get("is_awakened") else ""

                st.markdown(
                    f"""
<div class="card">
  <p style="color:{tc};font-weight:bold;font-size:0.95rem;margin:0 0 6px">🍎 {fr['fruit_name']}</p>
  <span class="badge badge-{fr['fruit_type'].lower().split()[0]}">{fr['fruit_type']}</span>
  {awakened_badge}
  <p style="color:#8b949e;font-size:0.8rem;margin:8px 0 4px">{owner_txt}</p>
  <p style="color:#6e7681;font-size:0.75rem;margin:0">{desc_short}</p>
</div>""",
                    unsafe_allow_html=True,
                )

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE : BOUNTY HISTORY
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "📈 Bounty History":
    st.title("📈 Évolution des Primes")

    c1, c2 = st.columns([3, 2])
    with c1:
        default_chars = ["Monkey D. Luffy", "Roronoa Zoro", "Vinsmoke Sanji"]
        selected = st.multiselect(
            "👤 Personnages",
            options=sorted(hist_full["name"].dropna().unique()),
            default=[n for n in default_chars if n in hist_full["name"].values],
        )
    with c2:
        crew_sel = st.selectbox(
            "⚓ Ou par équipage",
            ["—"] + sorted(hist_full["crew_name"].dropna().unique()),
        )

    df_h = hist_full.copy()
    if crew_sel != "—":
        df_h = df_h[df_h["crew_name"] == crew_sel]
    elif selected:
        df_h = df_h[df_h["name"].isin(selected)]

    if df_h.empty:
        st.info("Sélectionnez au moins un personnage ou un équipage.")
    else:
        df_h = df_h.sort_values("date")
        df_h["bounty_fmt"] = df_h["bounty_amount"].apply(fmt_bounty)

        fig = px.line(
            df_h, x="date", y="bounty_amount", color="name",
            markers=True,
            hover_data={"reason": True, "bounty_fmt": True, "bounty_amount": False},
            labels={"date": "Date", "bounty_amount": "Prime (฿)", "name": "Personnage", "bounty_fmt": "Prime"},
            title="Progression des primes",
        )
        fig.update_traces(line_width=2, marker_size=8)
        fig.update_layout(**PLOTLY_LAYOUT, yaxis_tickformat=",.0f")
        st.plotly_chart(fig, use_container_width=True)

        # Delta par personnage
        st.subheader("🚀 Évolution totale par personnage")
        stats = (
            df_h.groupby("name")["bounty_amount"]
            .agg(debut="min", actuel="max")
            .reset_index()
        )
        stats["delta"] = stats["actuel"] - stats["debut"]
        stats["x_actuel"] = stats["actuel"].apply(fmt_bounty)
        stats["x_delta"]  = stats["delta"].apply(fmt_bounty)

        fig2 = px.bar(
            stats.sort_values("actuel", ascending=False),
            x="name", y="actuel",
            color="actuel", color_continuous_scale=["#F39C12","#C0392B"],
            text="x_actuel",
            labels={"name":"","actuel":"Prime actuelle (฿)"},
        )
        fig2.update_traces(textposition="outside", textfont_color="#c9d1d9")
        fig2.update_layout(**PLOTLY_LAYOUT, coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)

        # Tableau
        st.subheader("📋 Historique détaillé")
        disp = df_h[["name","crew_name","date","bounty_amount","reason"]].copy()
        disp["bounty_amount"] = disp["bounty_amount"].apply(fmt_bounty)
        disp.columns = ["Personnage","Équipage","Date","Prime","Raison"]
        st.dataframe(disp.sort_values(["Personnage","Date"]), use_container_width=True, hide_index=True)
