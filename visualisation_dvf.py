import sqlite3

import matplotlib.pyplot as plt

import pandas as pd

import plotly.express as px

import seaborn as sns

conn = sqlite3.connect("data/dvf.db")
logements = pd.read_sql("SELECT * FROM logements", conn)
conn.close()

prix_median = logements.groupby("nom_commune")["prix_m2"].agg(["median", "count"]).round(2)

communes_fiables = prix_median[prix_median["count"] >= 30]

top10 = communes_fiables.sort_values("median", ascending=False).head(10)
print(top10)

top10 = top10.sort_values("median", ascending=True)

plt.figure(figsize=(8,5))

plt.barh(top10.index, top10["median"])

plt.title("Top 10 municipalities by median price per m2")
plt.xlabel("Median price per m2 (€)")
plt.ylabel("Municipality")

plt.tight_layout()
plt.savefig("figures/top10_communes.png")

plt.show()

# Build Histogram 

plt.figure(figsize=(8,5))

plt.hist(logements["prix_m2"], bins=50, edgecolor="white")

plt.title("Distribution of price per m2 - Haute Savoie 2025")
plt.xlabel("Price per m2 (€)")
plt.ylabel("Number of Sales")

plt.tight_layout()
plt.savefig("figures/distribution_prix_m2.png")

plt.show()

prix_outliers = logements[logements["prix_m2"] > 20000]
print(len(prix_outliers))

print(prix_outliers [["nom_commune", "type_local", "surface_reelle_bati", "valeur_fonciere", "prix_m2"]].sort_values("prix_m2", ascending=False).head(15))

# boxplot with seaborn

plt.figure(figsize=(8, 5))

sns.boxplot(data=logements, x="type_local", y="prix_m2")

plt.title("Price per m2 by type local")
plt.xlabel("Type local")
plt.ylabel("Price per m2(€)")

plt.tight_layout()
plt.savefig("figures/boxplot_type.png")
plt.show()

top5 = logements["nom_commune"].value_counts().head(5).index
print(top5)

logements_top5 = logements[logements["nom_commune"].isin(top5)]
print(f"Sales in the top 5 municipalities: {len(logements_top5)}")

plt.figure(figsize=(10, 5))

sns.boxplot(data=logements_top5, x="nom_commune", y="prix_m2")

plt.title("Price per m2 in the 5 most active municipalities")
plt.xlabel("Municipality")
plt.ylabel("Price per m2 (€)")

plt.tight_layout()
plt.savefig("figures/boxplot_top5_communes.png")

plt.show()

# scatterplot

plt.figure(figsize=(8, 5))

sns.scatterplot(data=logements, x="surface_reelle_bati", y="valeur_fonciere", hue="type_local", alpha=0.1, s=10)

plt.title("Price VS Surface by property type")
plt.xlabel("Surface m2")
plt.ylabel("Price (€)")

plt.xlim(0, 300)          # zoom on surfaces from 0 to 300 m2
plt.ylim(0, 2000000)      # price 0 to 2 millions €

plt.tight_layout()
plt.savefig("figures/scatter_surface_prix.png")

plt.show()

# Interactive charts with Plotly

fig = px.scatter(
    logements,
    x="surface_reelle_bati",
    y="valeur_fonciere",
    color="type_local",
    opacity=0.3,
    hover_data={"nom_commune": True, "nombre_pieces_principales": True, "prix_m2": ":.0f"}, # 0 decimal places
    title="Price vs Surface -- Haute-Savoie",
    labels={"surface_reelle_bati": "Surface (m2)",
    "valeur_fonciere": "Price (€)",
    "nom_commune": "Municipality",
    "nombre_pieces_principales": "Rooms",
    "prix_m2": "Price per m2 (€)",
    "type_local": "Property type"},

)
fig.show()

fig.write_html("figures/scatter_interactif.html")







