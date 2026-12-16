
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import json


def afficher_geographique():

    chemin = Path(__file__).resolve().parents[1] / "data" / "production_preparee.csv"
    df = pd.read_csv(chemin)
    chemin_geojson = (
        Path(__file__).resolve().parents[1]
        / "data" / "maps" / "tunisia-governorates-medium.geojson"
    )

    with open(chemin_geojson, "r", encoding="utf-8") as fichier:
        geojson = json.load(fichier)

    # Correspondance entre les noms du CSV et ceux du GeoJSON
    correspondance_noms = {
        "Ben Arous (Tunis Sud)": "Ben Arous",
        "Kassérine": "Kasserine",
        "Kebili": "Kébili",
        "Manubah": "La Manouba",
        "Sidi Bou Zid": "Sidi Bouzid"
    }

    # Créer une colonne avec les noms compatibles avec le GeoJSON
    df["Nom_Gouvernorat_Carte"] = (
        df["Nom_Gouvernorat"]
        .replace(correspondance_noms)
    )

    st.header("Analyse géographique de la production par gouvernorat")

    # Filtres
    annees = sorted(df["Annee"].unique())

    annee_min, annee_max = st.slider(
        "Période d'analyse",
        min_value=int(min(annees)),
        max_value=int(max(annees)),
        value=(int(min(annees)), int(max(annees))),
        key="geo_annees"
    )

    cultures = sorted(df["Nom_Culture"].unique())

    culture = st.selectbox(
        "Culture",
        ["Toutes"] + cultures,
        key="geo_culture"
    )

    # Filtrage
    data = df[
        df["Annee"].between(annee_min, annee_max)
    ].copy()

    if culture != "Toutes":
        data = data[data["Nom_Culture"] == culture]

    # Production par gouvernorat
    classement = (
        data.groupby("Nom_Gouvernorat", as_index=False)
        ["Production"].sum()
    )

    total = classement["Production"].sum()

    classement["Part de production (%)"] = (
        classement["Production"] / total * 100
        if total != 0 else 0
    )

    classement = classement.sort_values(
        "Production", ascending=False
    )

    classement["Rang"] = classement["Production"].rank(
        method="min", ascending=False
    ).astype(int)

    # KPI
    nb_producteurs = data[
        data["Production"] > 0
    ]["Id_Gouvernorat"].nunique()

    col1, col2 = st.columns(2)

    col1.metric("Nombre de gouvernorats producteurs", nb_producteurs)
    col2.metric("Production totale", f"{total:,.0f} tonnes")

    # Classement
    st.subheader("Classement des gouvernorats par production")

    st.dataframe(
        classement[
            ["Part de production (%)", "Rang",
             "Production", "Nom_Gouvernorat"]
        ].style.format({
            "Part de production (%)": "{:.2f} %",
            "Production": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    # Préparer les noms pour la carte
    classement["Nom_Gouvernorat_Carte"] = (
        classement["Nom_Gouvernorat"].replace(correspondance_noms)
    )

    # Carte interactive de la Tunisie
    st.subheader("Carte interactive de la production agricole")

    fig_carte = px.choropleth_map(
        classement,
        geojson=geojson,
        locations="Nom_Gouvernorat_Carte",
        featureidkey="properties.name_fr",
        color="Production",
        hover_name="Nom_Gouvernorat",
        hover_data={
            "Production": ":,.2f",
            "Nom_Gouvernorat_Carte": False
        },
        color_continuous_scale="YlOrRd",
        map_style="carto-positron",
        center={"lat": 34.0, "lon": 9.5},
        zoom=5,
        opacity=0.65,
        labels={"Production": "Production (tonnes)"}
    )

    fig_carte.update_geos(fitbounds="locations")

    fig_carte.update_layout(
        height=600,
        margin={"r": 0, "t": 0, "l": 0, "b": 0},
        coloraxis_colorbar_title="Production (tonnes)"
    )

    st.plotly_chart(fig_carte, use_container_width=True)

    st.caption(
        "Carte : Map Tunisia par Alaa Taieb. "
        "Données cartographiques © OpenStreetMap contributors."
    )

    # Tableau croisé
    st.subheader("Production par gouvernorat et par culture")

    tableau = pd.pivot_table(
        data,
        index="Nom_Gouvernorat",
        columns="Nom_Culture",
        values="Production",
        aggfunc="sum",
        fill_value=0,
        margins=True,
        margins_name="Total"
    )

    st.dataframe(
        tableau.style.format("{:,.2f}"),
        use_container_width=True
    )
