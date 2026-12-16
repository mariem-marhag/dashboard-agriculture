
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


def afficher_previsions():

    chemin = Path(__file__).resolve().parents[1] / "data" / "predictions_2024_2027.csv"
    df = pd.read_csv(chemin)

    st.header("Prévisions de la production agricole en Tunisie")

    # Filtres
    col1, col2, col3 = st.columns(3)

    with col1:
        cultures = sorted(df["Nom_Culture"].unique())
        culture = st.selectbox(
            "Culture",
            ["Toutes"] + cultures,
            key="prev_culture"
        )

    with col2:
        gouvernorats = sorted(df["Nom_Gouvernorat"].unique())
        gouvernorat = st.selectbox(
            "Gouvernorat",
            ["Tous"] + gouvernorats,
            key="prev_gouv"
        )

    with col3:
        scenarios = sorted(df["Scenario"].unique())
        scenario = st.selectbox(
            "Scénario",
            scenarios,
            key="prev_scenario"
        )

    # Filtrage
    data = df[df["Scenario"] == scenario].copy()

    if culture != "Toutes":
        data = data[data["Nom_Culture"] == culture]

    if gouvernorat != "Tous":
        data = data[data["Nom_Gouvernorat"] == gouvernorat]

    # KPI
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Production prévue totale",
        f"{data['Production_prevue'].sum():,.0f} tonnes"
    )

    col2.metric(
        "Superficie prévue totale",
        f"{data['Superficie_prevue'].sum():,.0f} ha"
    )

    col3.metric(
        "Rendement prévu global",
        f"{(
            data['Production_prevue'].sum() /
            data['Superficie_prevue'].sum()
        ):.2f} t/ha"
        if data["Superficie_prevue"].sum() > 0 else "N/A"
    )

    # Production prévue par année
    st.subheader("Évolution de la production prévue")

    annuel = (
        data.groupby("Annee", as_index=False)
        ["Production_prevue"].sum()
    )

    fig1 = px.line(
        annuel,
        x="Annee",
        y="Production_prevue",
        markers=True,
        labels={
            "Annee": "Année",
            "Production_prevue": "Production prévue (tonnes)"
        }
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Prévisions et intervalles
    st.subheader("Prévisions avec bornes basse et haute")

    bornes = (
        data.groupby("Annee", as_index=False)
        .agg({
            "Production_prevue": "sum",
            "Borne_basse": "sum",
            "Borne_haute": "sum"
        })
    )

    fig2 = px.line(
        bornes,
        x="Annee",
        y="Production_prevue",
        markers=True,
        labels={
            "Annee": "Année",
            "Production_prevue": "Production prévue"
        }
    )

    fig2.add_scatter(
        x=bornes["Annee"],
        y=bornes["Borne_haute"],
        mode="lines",
        name="Borne haute",
        line=dict(dash="dash")
    )

    fig2.add_scatter(
        x=bornes["Annee"],
        y=bornes["Borne_basse"],
        mode="lines",
        name="Borne basse",
        line=dict(dash="dash")
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Tableau détaillé
    st.subheader("Détail des prévisions")

    st.dataframe(
        data.sort_values(
            ["Annee", "Nom_Gouvernorat", "Nom_Culture"]
        ),
        use_container_width=True,
        hide_index=True
    )
