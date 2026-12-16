
import json
import pandas as pd

# Charger les données agricoles
df = pd.read_csv("../data/production_preparee.csv")

# Charger le fichier GeoJSON
with open(
        "../data/maps/tunisia-governorates-medium.geojson",
          "r", encoding="utf-8") as fichier:
    geojson = json.load(fichier)

# Noms des gouvernorats dans le CSV
noms_csv = sorted(df["Nom_Gouvernorat"].dropna().unique())

# Noms des gouvernorats dans le GeoJSON
noms_geojson = sorted([
    feature["properties"]["name_fr"]
    for feature in geojson["features"]
])

print("Gouvernorats dans le CSV :")
print(noms_csv)

print("\nGouvernorats dans le GeoJSON :")
print(noms_geojson)

print("\nNoms présents dans le CSV mais absents du GeoJSON :")
print(set(noms_csv) - set(noms_geojson))

print("\nNoms présents dans le GeoJSON mais absents du CSV :")
print(set(noms_geojson) - set(noms_csv))
