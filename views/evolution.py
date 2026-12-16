
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path


def afficher_evolution():

    chemin = Path(__file__).resolve().parents[1] / "data" / "production_preparee.csv"
    df = pd.read_csv(chemin)

    st.header("Évolution des superficies et croissance de la production")

    # Filtres
    col1, col2 = st.columns(2)

    cultures = sorted(df["Nom_Culture"].unique())
    gouvernorats = sorted(df["Nom_Gouvernorat"].unique())

    with col1:
        culture = st.selectbox(
            "Culture",
            ["Toutes"] + cultures,
            key="evol_culture"
        )

    with col2:
        gouvernorat = st.selectbox(
            "Gouvernorat",
            ["Tous"] + gouvernorats,
            key="evol_gouv"
        )

    annees = sorted(df["Annee"].unique())

    annee_min, annee_max = st.slider(
        "Période",
        int(min(annees)),
        int(max(annees)),
        (int(min(annees)), int(max(annees))),
        key="evol_annees"
    )

    data = df[
        df["Annee"].between(annee_min, annee_max)
    ].copy()

    if culture != "Toutes":
        data = data[data["Nom_Culture"] == culture]

    if gouvernorat != "Tous":
        data = data[data["Nom_Gouvernorat"] == gouvernorat]

    # Agrégation annuelle
    annuel = (
        data.groupby(["Annee", "Nom_Culture"], as_index=False)
        .agg({
            "Superficie": "sum",
            "Production": "sum"
        })
    )

    # Calcul de la croissance
    annuel = annuel.sort_values(["Nom_Culture", "Annee"])

    annuel["Croissance (%)"] = (
        annuel.groupby("Nom_Culture")["Production"]
        .pct_change() * 100
    )

    # Production de l'année précédente
    production_totale = (
        data.groupby("Annee")["Production"].sum()
        .sort_index()
    )

    comparaison = pd.DataFrame({
        "Annee": production_totale.index,
        "Production actuelle": production_totale.values,
        "Production précédente": production_totale.shift(1).values
    })

    comparaison["Croissance (%)"] = (
        (comparaison["Production actuelle"] -
         comparaison["Production précédente"])
        / comparaison["Production précédente"] * 100
    )

    derniere = comparaison.dropna()

    if not derniere.empty:
        croissance = derniere.iloc[-1]["Croissance (%)"]
        st.metric(
            f"Croissance {int(derniere.iloc[-1]['Annee'])} / "
            f"{int(derniere.iloc[-1]['Annee']) - 1}",
            f"{croissance:.2f} %"
        )

    # Graphique superficie
    st.subheader("Évolution de la superficie cultivée par culture")

    fig1 = px.line(
        annuel,
        x="Annee",
        y="Superficie",
        color="Nom_Culture",
        markers=True,
        labels={
            "Annee": "Année",
            "Superficie": "Superficie totale (hectares)"
        }
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Graphique croissance par culture
    st.subheader("Croissance annuelle de la production par culture (%)")

    fig2 = px.line(
        annuel.dropna(subset=["Croissance (%)"]),
        x="Annee",
        y="Croissance (%)",
        color="Nom_Culture",
        markers=True,
        labels={
            "Annee": "Année",
            "Croissance (%)": "Croissance de production (%)"
        }
    )

    fig2.add_hline(y=0, line_dash="dash", line_color="gray")

    st.plotly_chart(fig2, use_container_width=True)

    # Comparaison production actuelle / précédente
    st.subheader("Production de l'année et de l'année précédente")

    fig3 = go.Figure()

    fig3.add_trace(go.Scatter(
        x=comparaison["Annee"],
        y=comparaison["Production actuelle"],
        mode="lines+markers",
        name="Production totale"
    ))

    fig3.add_trace(go.Scatter(
        x=comparaison["Annee"],
        y=comparaison["Production précédente"],
        mode="lines+markers",
        name="Production année précédente"
    ))

    fig3.update_layout(
        xaxis_title="Année",
        yaxis_title="Production (tonnes)",
        hovermode="x unified"
    )

    st.plotly_chart(fig3, use_container_width=True)
