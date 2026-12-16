
import pandas as pd


# Appliquer les filtres sélectionnés
def filtrer_donnees(df, annee=None, culture=None, gouvernorat=None):

    resultat = df.copy()

    if annee is not None:
        resultat = resultat[resultat["Annee"] == annee]

    if culture is not None:
        resultat = resultat[resultat["Nom_Culture"] == culture]

    if gouvernorat is not None:
        resultat = resultat[
            resultat["Nom_Gouvernorat"] == gouvernorat
        ]

    return resultat


# 1. Production totale
def production_totale(df):
    return df["Production"].sum()


# 2. Superficie totale
def superficie_totale(df):
    return df["Superficie"].sum()


# 3. Rendement
def rendement(df):

    production = production_totale(df)
    superficie = superficie_totale(df)

    if pd.isna(superficie) or superficie == 0:
        return None

    return production / superficie


# 4. Production de l'année précédente
def production_annee_precedente(
    df, annee, culture=None, gouvernorat=None
):

    donnees = filtrer_donnees(
        df,
        annee=annee - 1,
        culture=culture,
        gouvernorat=gouvernorat
    )

    return production_totale(donnees)


# 5. Croissance de la production
def croissance_production(
    df, annee, culture=None, gouvernorat=None
):

    donnees_actuelles = filtrer_donnees(
        df, annee, culture, gouvernorat
    )

    actuelle = production_totale(donnees_actuelles)

    precedente = production_annee_precedente(
        df, annee, culture, gouvernorat
    )

    if pd.isna(precedente) or precedente == 0:
        return None

    return (actuelle - precedente) / precedente


# 6. Part de production d'un gouvernorat
def part_production(df, annee, gouvernorat, culture=None):

    # Production du gouvernorat sélectionné
    donnees_gouvernorat = filtrer_donnees(
        df, annee, culture, gouvernorat
    )

    production_gouvernorat = production_totale(
        donnees_gouvernorat
    )

    # ALL(Dim_Gouvernorat) :
    # On retire le filtre gouvernorat
    donnees_totales = filtrer_donnees(
        df, annee, culture
    )

    production_tous = production_totale(donnees_totales)

    if pd.isna(production_tous) or production_tous == 0:
        return None

    return production_gouvernorat / production_tous


# 7. Rang des gouvernorats
def rang_gouvernorat(df, annee, culture=None):

    donnees = filtrer_donnees(df, annee, culture)

    classement = (
        donnees.groupby("Nom_Gouvernorat")["Production"]
        .sum()
        .reset_index()
    )

    classement["Rang"] = classement["Production"].rank(
        method="min",
        ascending=False
    )

    return classement.sort_values("Rang")


# 8. Nombre de gouvernorats producteurs
def nb_gouvernorats_producteurs(
    df, annee=None, culture=None, gouvernorat=None
):

    donnees = filtrer_donnees(
        df, annee, culture, gouvernorat
    )

    producteurs = donnees[
        donnees["Production"] > 0
    ]

    return producteurs["Id_Gouvernorat"].nunique()
