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
- [x] Data collection, cleaning and analysis (Pandas, SQL)
- [x] Exploratory data analysis and visualization (Matplotlib, Seaborn, Plotly)
- [ ] Modeling and evaluation (Scikit-Learn)
- [ ] Deployment: FastAPI REST API and Docker containerization
- [ ] Final project: RAG real estate assistant

### Tech stack
Python 3.12 · Pandas · NumPy · SQLite · Matplotlib · Seaborn · Plotly · Git

### Data cleaning
From 64,622 raw sales to about 13,278 reliable housing sales:
1. Keep only houses and apartments (removes land, outbuildings and commercial premises)
2. Remove unrealistic prices (under 10,000 €) and surfaces (under 9 m2, 0 rooms)
3. Remove **grouped sales**: one sale can cover several housing units, with the total price
   repeated on each row, which creates absurd prices per m2. Only single-unit sales are kept.
4. Remove prices above 20,000 €/m2: a mix of data entry errors and real luxury properties
   (about 0.4% of the data). **Limitation**: the model will be less reliable for ultra-luxury.

### Key results
![Top 10 municipalities by median price per m2](figures/top10_communes.png)

![Distribution of price per m2](figures/distribution_prix_m2.png)

![Price per m2 by property type](figures/boxplot_type.png)

![Price per m2 in the 5 most active municipalities](figures/boxplot_top5_communes.png)

![Price vs surface by property type](figures/scatter_surface_prix.png)

An interactive version of the scatter plot is available in
[`figures/scatter_interactif.html`](figures/scatter_interactif.html) (download it and open it in a browser).

![Correlation matrix of housing features](figures/correlation_matrix.png)

### Key insights
- **Location drives prices.** The median price per m2 ranges from about 3,700 € (Annemasse) to more than 10,000 € (Chamonix).
- **Houses and apartments have almost the same price per m2.** Houses cost more in total only because they are larger.
- **Surface is strongly linked to total price (correlation 0.68)**, but not to price per m2 (-0.07): the remaining differences come mainly from location.
- **Annecy is the most heterogeneous market** (coefficient of variation of 36%), as the municipality merges very different neighborhoods since 2017.
- **Surface and number of rooms are highly correlated (0.84)**: this redundancy will be taken into account in the model.
- **Price per m2 will not be used as a model input**, since it is computed from the price itself (data leakage).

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
python exploration_dvf.py      # cleans the data and creates data/dvf.db
python visualisation_dvf.py    # creates the charts in figures/
python statistiques_dvf.py     # descriptive statistics and correlation matrix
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
- [x] Collecte, nettoyage et analyse des données (Pandas, SQL)
- [x] Analyse exploratoire et visualisation (Matplotlib, Seaborn, Plotly)
- [ ] Modélisation et évaluation (Scikit-Learn)
- [ ] Mise en production : API FastAPI et conteneurisation Docker
- [ ] Projet final : assistant immobilier RAG

### Stack technique
Python 3.12 · Pandas · NumPy · SQLite · Matplotlib · Seaborn · Plotly · Git

### Nettoyage des données
De 64 622 ventes brutes à environ 13 278 ventes de logements fiables :
1. Garder uniquement les maisons et appartements (retire terrains, dépendances et locaux commerciaux)
2. Retirer les prix (moins de 10 000 €) et surfaces (moins de 9 m², 0 pièce) non réalistes
3. Retirer les **ventes groupées** : une vente peut porter sur plusieurs logements, avec le prix
   total répété sur chaque ligne, ce qui crée des prix au m² absurdes. Seules les ventes d'un
   seul logement sont conservées.
4. Retirer les prix supérieurs à 20 000 €/m² : un mélange d'erreurs de saisie et de vrais biens
   de luxe (environ 0,4 % des données). **Limite** : le modèle sera moins fiable sur l'ultra-luxe.

### Résultats clés
![Top 10 des communes par prix médian au m²](figures/top10_communes.png)

![Distribution du prix au m²](figures/distribution_prix_m2.png)

![Prix au m² par type de bien](figures/boxplot_type.png)

![Prix au m² dans les 5 communes les plus actives](figures/boxplot_top5_communes.png)

![Prix selon la surface, par type de bien](figures/scatter_surface_prix.png)

Une version interactive du nuage de points est disponible dans
[`figures/scatter_interactif.html`](figures/scatter_interactif.html) (à télécharger et ouvrir dans un navigateur).

![Matrice de corrélation des caractéristiques des logements](figures/correlation_matrix.png)

### Enseignements clés
- **La localisation fait le prix.** Le prix médian au m² va d'environ 3 700 € (Annemasse) à plus de 10 000 € (Chamonix).
- **Maisons et appartements ont presque le même prix au m².** Les maisons coûtent plus cher au total uniquement parce qu'elles sont plus grandes.
- **La surface est fortement liée au prix total (corrélation de 0,68)**, mais pas au prix au m² (-0,07) : les écarts restants viennent surtout de la localisation.
- **Annecy est le marché le plus hétérogène** (coefficient de variation de 36 %), car la commune regroupe depuis 2017 des quartiers très différents.
- **Surface et nombre de pièces sont très corrélés (0,84)** : cette redondance sera prise en compte dans le modèle.
- **Le prix au m² ne sera pas utilisé comme donnée d'entrée du modèle**, car il est calculé à partir du prix lui-même (fuite de données).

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
python exploration_dvf.py      # nettoie les données et crée data/dvf.db
python visualisation_dvf.py    # crée les graphiques dans figures/
python statistiques_dvf.py     # statistiques descriptives et matrice de corrélation
```