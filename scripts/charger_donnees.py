
import pandas as pd
from pathlib import Path

# Chemin du dossier des données
dossier = Path("../data")

# Chargement des tables
fact = pd.read_csv(dossier / "Fact_Production_Agricole.csv")
date = pd.read_csv(dossier / "Dim_Date.csv")
gouvernorat = pd.read_csv(dossier / "Dim_Gouvernorat.csv")
culture = pd.read_csv(dossier / "Dim_Culture.csv")
predictions = pd.read_csv(dossier / "predictions_2024_2027.csv")

tables = {
    "FAIT PRODUCTION": fact,
    "DIMENSION DATE": date,
    "DIMENSION GOUVERNORAT": gouvernorat,
    "DIMENSION CULTURE": culture,
    "PREDICTIONS ML": predictions
}

# Vérification des tables
for nom, df in tables.items():

    print("\n" + "=" * 50)
    print(nom)
    print("=" * 50)

    print("Dimensions :", df.shape)
    print("\nColonnes :")
    print(df.columns.tolist())

    print("\nTypes :")
    print(df.dtypes)

    print("\nValeurs manquantes :")
    print(df.isnull().sum())

    print("\nNombre de doublons :", df.duplicated().sum())


# Vérification des clés des dimensions
print("\n===== VERIFICATION DES CLES =====")

print("Dates uniques :", date["Date"].nunique())
print("Dates totales :", len(date))

print("Gouvernorats uniques :",
      gouvernorat["Id_Gouvernorat"].nunique())

print("Cultures uniques :",
      culture["Id_Culture"].nunique())

# Vérification des valeurs de scénario
print("\nScénarios disponibles :")
print(predictions["Scenario"].unique())
