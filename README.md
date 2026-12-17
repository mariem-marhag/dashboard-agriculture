# Dashboard Agriculture BI – Analyse de la production agricole en Tunisie

**Application en ligne :** https://dashboard-agriculture.streamlit.app/

## 1. Présentation du projet

Ce projet consiste à développer une application décisionnelle permettant d'analyser la production agricole en Tunisie à travers trois cultures principales :

- Pomme de terre
- Tomate
- Pastèque

L'analyse couvre la période **2013–2023** et permet d'étudier les variations de production, les superficies cultivées et les rendements selon les gouvernorats et les années.

Le projet intègre également un module de Machine Learning permettant de simuler l'évolution de la production agricole entre 2024 et 2027 selon différents scénarios.

## 2. Objectifs du projet

- Analyser la production agricole par culture, gouvernorat et année.
- Identifier les principaux gouvernorats producteurs.
- Suivre l'évolution des superficies et des rendements.
- Comparer les performances agricoles des différentes régions.
- Visualiser les tendances et les variations annuelles.
- Simuler différents scénarios de production agricole future.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Microsoft Power BI | Création des tableaux de bord initiaux |
| Python | Développement de l'application et Machine Learning |
| Streamlit | Interface web interactive |
| Pandas | Manipulation et traitement des données |
| Plotly | Visualisations interactives |
| Scikit-learn | Entraînement et évaluation des modèles ML |
| Git & GitHub | Gestion et hébergement du code source |

## 4. Sources de données

Les données proviennent de l'Atlas électronique du ReSAKSS (eAtlas), basé sur les statistiques de l'ONAGRI (Observatoire National de l'Agriculture).

Source : https://eatlas.resakss.org/fr/tunisia/downloads

Les données couvrent :
- 24 gouvernorats tunisiens.
- 3 cultures agricoles.
- 11 années (2013–2023).
- 792 observations dans la table de faits.

## 5. Fonctionnalités de l'application

L'application comporte cinq espaces d'analyse :

### 5.1 Vue d'ensemble

- Indicateurs clés : production totale, superficie totale et rendement.
- Évolution de la production par culture.
- Répartition de la production entre les trois cultures.

### 5.2 Analyse géographique

- Carte interactive de la Tunisie.
- Répartition de la production par gouvernorat.
- Classement des gouvernorats producteurs.
- Comparaison des cultures entre les régions.

### 5.3 Évolution et croissance

- Évolution annuelle des superficies cultivées.
- Comparaison de la production entre deux années.
- Analyse des taux de croissance.

### 5.4 Analyse des rendements

- Comparaison des rendements par culture.
- Évolution des rendements dans le temps.
- Classement des gouvernorats.
- Relation entre superficie et production.

### 5.5 Prévisions agricoles

- Visualisation des projections de production de 2024 à 2027.
- Comparaison de trois scénarios : Baisse, Stable et Relance.
- Analyse des intervalles d'incertitude.
- Exploration des résultats par culture et gouvernorat.

## 6. Machine Learning

Plusieurs modèles ont été évalués avec une validation temporelle sur les années 2019–2023 :

- Ridge Regression
- Random Forest
- Gradient Boosting
- Ensemble Learning

Les modèles ont été comparés à deux références simples : le modèle naïf (année précédente) et la moyenne des trois dernières années.

Le modèle Ensemble a été retenu avec un WAPE global d'environ **22 %**.

Les projections reposent sur trois hypothèses d'évolution annuelle des superficies :

| Scénario | Variation annuelle |
|---|---:|
| Baisse | -3 % |
| Stable | 0 % |
| Relance | +3 % |

Ces scénarios constituent des simulations et non des prévisions certaines.

## 7. Structure du projet

```text
dashboard_agriculture/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── Dim_Culture.csv
│   ├── Dim_Date.csv
│   ├── Dim_Gouvernorat.csv
│   ├── Fact_Production_Agricole.csv
│   ├── predictions_2024_2027.csv
│   ├── production_preparee.csv
│   └── maps/
│       └── tunisia-governorates-medium.geojson
│
├── scripts/
│   ├── charger_donnees.py
│   ├── convertir_donnees.py
│   ├── inspecter_carte.py
│   ├── inspection.py
│   ├── mesures.py
│   ├── preparer_donnees.py
│   ├── tester_mesures.py
│   ├── verifier_noms_carte.py
│   └── verifier_relations.py
│
├── src/
│   └── measures.py
│
└── views/
    ├── vue_ensemble.py
    ├── geographique.py
    ├── evolution.py
    ├── rendement.py
    └── previsions.py
```

## 8. Installation et exécution

### 8.1 Cloner le dépôt

```bash
git clone https://github.com/mariem-marhag/dashboard-agriculture.git
```

### 8.2 Accéder au dossier

```bash
cd dashboard-agriculture
```

### 8.3 Créer un environnement virtuel

```bash
python -m venv .venv
```

### 8.4 Activer l'environnement

Sous Windows :

```bash
.venv\Scripts\activate
```

### 8.5 Installer les dépendances

```bash
pip install -r requirements.txt
```

### 8.6 Lancer l'application

```bash
streamlit run app.py
```

L'application sera accessible à l'adresse :

```text
http://localhost:8501
```

## 9. Déploiement

L'application est déployée sur Streamlit Community Cloud.
Application en ligne : https://dashboard-agriculture.streamlit.app/

Dépôt GitHub : https://github.com/mariem-marhag/dashboard-agriculture

10. Limites du projet

Les données historiques disponibles couvrent la période 2013–2023.

Les facteurs climatiques, les prix et les coûts de production ne sont pas intégrés.

Les projections dépendent des hypothèses d'évolution des superficies.

La précision du Machine Learning reste limitée par la courte période historique disponible.

11. Réalisation

Projet académique réalisé dans le cadre de la formation Business Intelligence à l'École Supérieure d'Économie Numérique (ESEN), Université de la Manouba.

Dashboard Agriculture BI – Analyse et simulation de la production agricole tunisienne.
