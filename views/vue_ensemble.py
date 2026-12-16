
import streamlit as st
import pandas as pd
from pathlib import Path


def afficher_vue_ensemble():

    # Chargement des données
    chemin = Path(__file__).resolve().parents[1] / "data" / "production_preparee.csv"
    df = pd.read_csv(chemin)

    st.header("Production agricole en Tunisie : vue d'ensemble")

    # Filtres
    st.sidebar.subheader("Filtres de la vue d'ensemble")

    annees = sorted(df["Annee"].dropna().unique())

    annee_selectionnee = st.sidebar.selectbox(
        "Année",
        ["Toutes"] + annees
    )

    gouvernorats = sorted(df["Nom_Gouvernorat"].dropna().unique())

    gouvernorat_selectionne = st.sidebar.selectbox(
        "Gouvernorat",
        ["Tous"] + gouvernorats
    )

    cultures = sorted(df["Nom_Culture"].dropna().unique())

    culture_selectionnee = st.sidebar.radio(
        "Culture",
        ["Toutes"] + cultures
    )

    # Application des filtres
    df_filtre = df.copy()

    if annee_selectionnee != "Toutes":
        df_filtre = df_filtre[
            df_filtre["Annee"] == annee_selectionnee
        ]

    if gouvernorat_selectionne != "Tous":
        df_filtre = df_filtre[
            df_filtre["Nom_Gouvernorat"] == gouvernorat_selectionne
        ]

    if culture_selectionnee != "Toutes":
        df_filtre = df_filtre[
            df_filtre["Nom_Culture"] == culture_selectionnee
        ]

    # Calcul des KPI
    production = df_filtre["Production"].sum()
    superficie = df_filtre["Superficie"].sum()

    rendement = (
        production / superficie
        if superficie > 0 else 0
    )

    # Affichage des KPI
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Production totale",
        f"{production / 1_000_000:.2f} M tonnes"
    )

    col2.metric(
        "Rendement",
        f"{rendement:.2f} t/ha"
    )

    col3.metric(
        "Superficie totale",
        f"{superficie / 1_000:.2f} K hectares"
    )

    st.divider()

    # Préparation de la production annuelle par culture
    evolution = (
        df_filtre.groupby(["Annee", "Nom_Culture"], as_index=False)
        ["Production"].sum()
    )

    # Préparation de la répartition par culture
    repartition = (
        df_filtre.groupby("Nom_Culture", as_index=False)
        ["Production"].sum()
    )

    # Deux colonnes pour les graphiques
    col1, col2 = st.columns(2)

    # Graphique linéaire
    with col1:
        st.subheader("Production totale par année et par culture")

        import plotly.express as px

        fig_evolution = px.line(
            evolution,
            x="Annee",
            y="Production",
            color="Nom_Culture",
            markers=False,
            labels={
                "Annee": "Année",
                "Production": "Production totale (tonnes)",
                "Nom_Culture": "Culture"
            },
            color_discrete_map={
                "Pastèque": "#2196F3",
                "Pomme de terre": "#2525A5",
                "Tomate": "#E8753E"
            }
        )

        fig_evolution.update_layout(
            legend_title_text="Nom_Culture",
            hovermode="x unified"
        )

        st.plotly_chart(fig_evolution, use_container_width=True)

    # Graphique en anneau
    with col2:
        st.subheader("Production totale par culture")

        fig_repartition = px.pie(
            repartition,
            names="Nom_Culture",
            values="Production",
            hole=0.55,
            color="Nom_Culture",
            color_discrete_map={
                "Pastèque": "#2196F3",
                "Pomme de terre": "#2525A5",
                "Tomate": "#E8753E"
            }
        )

        fig_repartition.update_traces(
            textinfo="value+percent",
            textposition="outside"
        )

        st.plotly_chart(fig_repartition, use_container_width=True)

