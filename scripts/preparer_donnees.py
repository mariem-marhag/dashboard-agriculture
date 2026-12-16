
import pandas as pd
from pathlib import Path

dossier = Path("../data")

# 1. Charger les tables
fact = pd.read_csv(dossier / "Fact_Production_Agricole.csv")
date = pd.read_csv(dossier / "Dim_Date.csv")
gouvernorat = pd.read_csv(dossier / "Dim_Gouvernorat.csv")
culture = pd.read_csv(dossier / "Dim_Culture.csv")

# 2. Convertir la date Excel en vraie date
date["Date_calendrier"] = pd.to_datetime(
    date["Date"],
    unit="D",
    origin="1899-12-30"
)

# 3. Fusionner la table de faits avec les dimensions
df = fact.merge(
    date,
    on="Date",
    how="left",
    validate="many_to_one"
)

df = df.merge(
    gouvernorat,
    on="Id_Gouvernorat",
    how="left",
    validate="many_to_one"
)

df = df.merge(
    culture,
    on="Id_Culture",
    how="left",
    validate="many_to_one"
)

# 4. Afficher le résultat
print("Dimensions finales :", df.shape)

print("\nColonnes disponibles :")
print(df.columns.tolist())

print("\nAperçu des données :")
print(df.head())

print("\nPériode couverte :")
print(df["Date_calendrier"].min())
print(df["Date_calendrier"].max())

# 5. Vérifier les valeurs manquantes
print("\nValeurs manquantes :")
print(df.isnull().sum())

# 6. Enregistrer la table préparée
df.to_csv(
    dossier / "production_preparee.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTable préparée enregistrée avec succès !")
