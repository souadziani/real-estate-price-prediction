# Real Estate Price Estimation: End-to-End Project

🇬🇧 [English](#english) · 🇫🇷 [Français](#français)

---

## English

Personal Data Science project covering the full lifecycle of a model,
from raw data to a deployable API.

### Goal
Estimate the price of a property from its characteristics
(surface area, location, number of rooms...) and serve the model
through a REST API.

### Project steps
- [x] Python code structure (classes, virtual environment, dependency management)
- [x] Data collection, cleaning and analysis (Pandas)
- [ ] Exploratory data analysis and visualization
- [ ] Modeling and evaluation (Scikit-Learn)
- [ ] Deployment: FastAPI REST API and Docker containerization

### Tech stack
Python 3.12 · Pandas · NumPy · Git

### Key results
![Top 10 municipalities by median price per m2](figures/top10_communes.png)
![Distribution of price per m2](figures/distribution_prix_m2.png)
![Price per m2 by property type](figures/boxplot_type.png)
![Price per m2 in the 5 most active municipalities](figures/boxplot_top5_communes.png)
![Price vs surface by property type](figures/scatter_surface_prix.png)

### Data
This project uses the official French property sales database
**DVF (Demandes de Valeurs Foncières)**, published by the French tax administration
on data.gouv.fr. The data is not included in this repository.

To run the project, download the 2025 sales for Haute-Savoie (department 74):
https://files.data.gouv.fr/geo-dvf/latest/csv/2025/departements/74.csv.gz

and place the file in a `data/` folder at the root of the project.

### Installation
```bash
pip install -r requirements.txt
```

---

## Français

Projet personnel de Data Science couvrant toute la chaîne de valeur d'un modèle,
de la donnée brute jusqu'à une API déployable.

### Objectif
Estimer le prix d'un logement à partir de ses caractéristiques
(surface, localisation, nombre de pièces...) et exposer le modèle
via une API REST.

### Étapes du projet
- [x] Structuration du code Python (classes, environnement virtuel, gestion des dépendances)
- [x] Collecte, nettoyage et analyse des données (Pandas)
- [ ] Analyse exploratoire et visualisation
- [ ] Modélisation et évaluation (Scikit-Learn)
- [ ] Mise en production : API FastAPI et conteneurisation Docker

### Stack technique
Python 3.12 · Pandas · NumPy · Git

### Résultats clés
![Top 10 des communes par prix médian au m²](figures/top10_communes.png)
![Distribution du prix au m²](figures/distribution_prix_m2.png)
![Prix au m² par type de bien](figures/boxplot_type.png)
![Prix au m² dans les 5 communes les plus actives](figures/boxplot_top5_communes.png)
![Prix selon la surface, par type de bien](figures/scatter_surface_prix.png)

### Données
Ce projet utilise la base officielle des ventes immobilières françaises
**DVF (Demandes de Valeurs Foncières)**, publiée par l'administration fiscale
sur data.gouv.fr. Les données ne sont pas incluses dans ce dépôt.

Pour lancer le projet, téléchargez les ventes 2025 de Haute-Savoie (département 74) :
https://files.data.gouv.fr/geo-dvf/latest/csv/2025/departements/74.csv.gz

et placez le fichier dans un dossier `data/` à la racine du projet.

### Installation
```bash
pip install -r requirements.txt
```