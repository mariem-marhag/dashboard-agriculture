
import json

chemin = "data/maps/tunisia-governorates-medium.geojson"

with open(chemin, "r", encoding="utf-8") as fichier:
    geojson = json.load(fichier)

print("Type :", geojson["type"])
print("Nombre de gouvernorats :", len(geojson["features"]))

print("\nChamps disponibles :")

for feature in geojson["features"][:3]:
    print(feature["properties"])
