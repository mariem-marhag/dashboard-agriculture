
import pandas as pd
from pathlib import Path

# Dossier contenant les fichiers Excel
dossier = Path("../data")

fichiers = {
    "Fact_Production_Agricole.xlsx": "Fact_Production_Agricole.csv",
    "date.xlsx": "Dim_Date.csv",
    "dim_Gouvernorat.xlsx": "Dim_Gouvernorat.csv",
    "dim_culture.xlsx": "Dim_Culture.csv"
}

for fichier_excel, fichier_csv in fichiers.items():

    chemin_excel = dossier / fichier_excel
    chemin_csv = dossier / fichier_csv

    df = pd.read_excel(chemin_excel)

    df.to_csv(
        chemin_csv,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"{fichier_csv} créé avec succès : {df.shape}")
