
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


def afficher_rendement():

    chemin = Path(__file__).resolve().parents[1] / "data" / "production_preparee.csv"
    df = pd.read_csv(chemin)

    st.header("Performance agricole : analyse du rendement")

    # Filtres
    col1, col2 = st.columns(2)

    gouvernorats = sorted(df["Nom_Gouvernorat"].unique())
    cultures = sorted(df["Nom_Culture"].unique())
    annees = sorted(df["Annee"].unique())

    with col1:
        gouvernorat = st.selectbox(
            "Gouvernorat",
            ["Tous"] + gouvernorats,
            key="rend_gouv"
        )

    with col2:
        culture = st.selectbox(
            "Culture",
            ["Toutes"] + cultures,
            key="rend_culture"
        )

    annee_min, annee_max = st.slider(
        "Période",
        int(min(annees)),
        int(max(annees)),
        (int(min(annees)), int(max(annees))),
        key="rend_annees"
    )

    data = df[
        df["Annee"].between(annee_min, annee_max)
    ].copy()

    if gouvernorat != "Tous":
        data = data[data["Nom_Gouvernorat"] == gouvernorat]

    if culture != "Toutes":
        data = data[data["Nom_Culture"] == culture]

    # Calcul du rendement par gouvernorat
    rendement_gouv = (
        data.groupby("Nom_Gouvernorat")
        .agg({
            "Production": "sum",
            "Superficie": "sum"
        })
        .reset_index()
    )

    rendement_gouv["Rendement"] = (
        rendement_gouv["Production"] /
        rendement_gouv["Superficie"]
    )

    rendement_gouv = rendement_gouv[
        rendement_gouv["Superficie"] > 0
    ]

    # Rendement annuel par culture
    annuel = (
        data.groupby(["Annee", "Nom_Culture"])
        .agg({
            "Production": "sum",
            "Superficie": "sum"
        })
        .reset_index()
    )

    annuel["Rendement"] = (
        annuel["Production"] / annuel["Superficie"]
    )

    annuel = annuel[annuel["Superficie"] > 0]

    # Rendement par culture
    rendement_culture = (
        data.groupby("Nom_Culture")
        .agg({
            "Production": "sum",
            "Superficie": "sum"
        })
        .reset_index()
    )

    rendement_culture["Rendement"] = (
        rendement_culture["Production"] /
        rendement_culture["Superficie"]
    )

    rendement_culture = rendement_culture[
        rendement_culture["Superficie"] > 0
    ]

    # Nuage de points
    st.subheader("Relation entre superficie et production par gouvernorat et culture")

    scatter = (
        data.groupby(["Nom_Gouvernorat", "Nom_Culture"])
        .agg({
            "Superficie": "sum",
            "Production": "sum"
        })
        .reset_index()
    )

    fig1 = px.scatter(
        scatter,
        x="Superficie",
        y="Production",
        color="Nom_Culture",
        hover_name="Nom_Gouvernorat",
        labels={
            "Superficie": "Superficie totale (ha)",
            "Production": "Production totale (tonnes)"
        }
    )

    st.plotly_chart(fig1, use_container_width=True)

    col1, col2 = st.columns(2)

    # Rendement par gouvernorat
    with col1:
        st.subheader("Rendement par gouvernorat (t/ha)")

        fig2 = px.bar(
            rendement_gouv.sort_values("Rendement"),
            x="Rendement",
            y="Nom_Gouvernorat",
            orientation="h",
            labels={
                "Rendement": "Rendement (t/ha)",
                "Nom_Gouvernorat": "Gouvernorat"
            },
            color="Rendement",
            color_continuous_scale="YlGn"
        )

        # Donner suffisamment d'espace aux 24 noms
        fig2.update_layout(
            height=max(550, len(rendement_gouv) * 28),
            margin=dict(l=120, r=30, t=30, b=40),
            coloraxis_showscale=False
        )

        fig2.update_yaxes(
            automargin=True,
            tickfont=dict(size=11)
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Évolution du rendement
    with col2:
        st.subheader("Évolution du rendement par culture")

        fig3 = px.line(
            annuel,
            x="Annee",
            y="Rendement",
            color="Nom_Culture",
            markers=True,
            labels={
                "Annee": "Année",
                "Rendement": "Rendement (t/ha)"
            }
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Rendement moyen par culture
    st.subheader("Rendement moyen par culture (t/ha)")

    fig4 = px.bar(
        rendement_culture.sort_values("Rendement"),
        x="Rendement",
        y="Nom_Culture",
        orientation="h",
        labels={"Rendement": "Rendement (t/ha)"}
    )

    st.plotly_chart(fig4, use_container_width=True)
