
import pandas as pd
from pathlib import Path

dossier = Path("../data")

# Chargement des tables
fact = pd.read_csv(dossier / "Fact_Production_Agricole.csv")
date = pd.read_csv(dossier / "Dim_Date.csv")
gouvernorat = pd.read_csv(dossier / "Dim_Gouvernorat.csv")
culture = pd.read_csv(dossier / "Dim_Culture.csv")

# Vérification des relations
relations = [
    ("Date", date, "Date"),
    ("Id_Gouvernorat", gouvernorat, "Id_Gouvernorat"),
    ("Id_Culture", culture, "Id_Culture")
]

for colonne_fact, dimension, colonne_dimension in relations:

    resultat = fact.merge(
        dimension[[colonne_dimension]],
        left_on=colonne_fact,
        right_on=colonne_dimension,
        how="left",
        indicator=True,
        validate="many_to_one"
    )

    non_correspondances = resultat[
        resultat["_merge"] == "left_only"
    ]

    print("\n------------------------------")
    print("Relation :", colonne_fact)
    print("Lignes dans la table de faits :", len(fact))
    print("Correspondances :", (resultat["_merge"] == "both").sum())
    print("Sans correspondance :", len(non_correspondances))

    if len(non_correspondances) > 0:
        print("Valeurs non trouvées :")
        print(non_correspondances[colonne_fact].unique())
