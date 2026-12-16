
import pandas as pd

df = pd.read_csv("../data/production_preparee.csv")

def calculer_kpi(data, titre):
    production = data["Production"].sum()
    superficie = data["Superficie"].sum()

    rendement = (
        production / superficie
        if superficie != 0 else None
    )

    print("\n==========", titre, "==========")
    print(f"Production totale : {production:,.2f}")
    print(f"Superficie totale : {superficie:,.2f}")
    print(f"Rendement : {rendement:.2f} t/ha")

# 1. Vue globale : 2013 à 2023
calculer_kpi(df, "VUE GLOBALE 2013-2023")

# 2. Année 2020 uniquement
df_2020 = df[df["Annee"] == 2020]
calculer_kpi(df_2020, "ANNEE 2020")

# 3. Production par culture sur toute la période
print("\n===== PRODUCTION PAR CULTURE 2013-2023 =====")

culture = (
    df.groupby("Nom_Culture")["Production"]
    .sum()
    .sort_values(ascending=False)
)

print(culture)

print("\n===== PART DE CHAQUE CULTURE =====")
print((culture / culture.sum() * 100).round(2))

# 4. Production par année et par culture
print("\n===== PRODUCTION ANNUELLE PAR CULTURE =====")

evolution = df.pivot_table(
    index="Annee",
    columns="Nom_Culture",
    values="Production",
    aggfunc="sum"
)

print(evolution.round(2))
