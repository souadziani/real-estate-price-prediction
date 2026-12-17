import sqlite3

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

conn = sqlite3.connect("data/dvf.db")
logements = pd.read_sql("SELECT * FROM logements", conn)
conn.close()

# 5 most active municipalities
top5 = logements["nom_commune"].value_counts().head(5).index

logements_top5 = logements[logements["nom_commune"].isin(top5)]

# Statistics of price per m2 by municipality
stats = logements_top5.groupby("nom_commune")["prix_m2"].agg(["mean", "median", "std", "count"])

# Round and sort by standard deviation
stats = stats.round(0).sort_values("std", ascending=False)
print(stats)

stats["coef_variation"] = (stats["std"] / stats["mean"]* 100).round(1)
print(stats.sort_values("coef_variation", ascending=False))

# Correlation PART

# Correlation matrix
matrice = logements[["valeur_fonciere", "surface_reelle_bati", "nombre_pieces_principales", "surface_terrain", "prix_m2"]].corr()
print(matrice.round(2))

# Heatmap of matrix
plt.figure(figsize=(6, 5))

sns.heatmap(
    matrice,
    annot=True,
    fmt=".2F",
    cmap="RdBu_r",
    vmin=-1, vmax=1 
)

plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("figures/Heatmap_Correlation.png")

plt.show()
