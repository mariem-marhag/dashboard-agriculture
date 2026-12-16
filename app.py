
import streamlit as st

from views.vue_ensemble import afficher_vue_ensemble
from views.geographique import afficher_geographique
from views.evolution import afficher_evolution
from views.rendement import afficher_rendement
from views.previsions import afficher_previsions


# Configuration de la page
st.set_page_config(
    page_title="Production agricole en Tunisie",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Personnalisation du design
st.markdown("""
<style>

/* Fond général */
.stApp {
    background-color: #F5F3E9;
}

/* Zone principale */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Titres */
h1, h2, h3 {
    color: #244B35 !important;
    font-weight: 700;
}

/* Barre latérale */
[data-testid="stSidebar"] {
    background-color: #244B35;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Boutons radio de navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background-color: transparent;
    padding: 8px;
    border-radius: 8px;
}

/* Cartes KPI */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5D8;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

[data-testid="stMetricLabel"] {
    color: #55745D;
}

[data-testid="stMetricValue"] {
    color: #244B35;
    font-weight: bold;
}

/* Conteneurs et tableaux */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Séparateurs */
hr {
    border-color: #D8DFD1;
}
/* Afficher les valeurs KPI en entier */
[data-testid="stMetricValue"] {
    overflow: visible !important;
    white-space: normal !important;
}

[data-testid="stMetricValue"] div {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    overflow-wrap: anywhere !important;
    font-size: clamp(16px, 2vw, 28px) !important;
    line-height: 1.3 !important;
}

</style>
""", unsafe_allow_html=True)


# En-tête principal
st.title("🌱 Production agricole en Tunisie")

st.markdown(
    """
    <p style="
        color: #647568;
        font-size: 17px;
        margin-top: -10px;
    ">
        Tableau de bord interactif d'analyse et de prévision
        de la production agricole tunisienne.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# Navigation
st.sidebar.markdown("# 🌿 Agriculture BI")
st.sidebar.markdown("---")

st.sidebar.caption("NAVIGATION PRINCIPALE")

page = st.sidebar.radio(
    "Choisir une page :",
    [
        "Vue d'ensemble",
        "Analyse géographique",
        "Évolution et croissance",
        "Performance agricole",
        "Prévisions ML"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div style="text-align:center; padding:15px 5px;">
        <p style="font-size:25px;">🌾</p>
        <p style="font-size:13px;">
            Analyse des données agricoles<br>
            Tunisie | 2013–2027
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# Affichage des pages
if page == "Vue d'ensemble":
    afficher_vue_ensemble()

elif page == "Analyse géographique":
    afficher_geographique()

elif page == "Évolution et croissance":
    afficher_evolution()

elif page == "Performance agricole":
    afficher_rendement()

elif page == "Prévisions ML":
    afficher_previsions()
