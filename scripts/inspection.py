import os
import pandas as pd

fichiers = os.listdir("../data")
print("Fichiers dans data/ :", fichiers)

for nom in fichiers:
    chemin = f"data/{nom}"
    if nom.lower().endswith(".xlsx"):
        feuilles = pd.ExcelFile(chemin).sheet_names
        print(f"\n===== {nom} : feuilles = {feuilles} =====")
        df = pd.read_excel(chemin)          # première feuille
    elif nom.lower().endswith(".csv"):
        print(f"\n===== {nom} =====")
        df = pd.read_csv(chemin, sep=None, engine="python", encoding="utf-8-sig")
    else:
        continue

    print(f"{df.shape[0]} lignes x {df.shape[1]} colonnes")
    print(df.dtypes)
    print(df.head(3).to_string())
    manquantes = df.isna().sum()
    manquantes = manquantes[manquantes > 0]
    print("Valeurs manquantes :", manquantes.to_dict() if len(manquantes) else "aucune")