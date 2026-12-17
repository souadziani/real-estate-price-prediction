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


# Probabilities

# The reference point: the median price per m2 using every sale in Annecy
annecy = logements[logements["nom_commune"] == "Annecy"]
print(f"True median ({len(annecy)} sales): {annecy['prix_m2'].median():.0f}")
print()

# Five agents who only look at 5 sales each
# Each seed draws a different set of sales, like a different agent
for graine in [1, 2, 3, 4, 5]:
    echantillon = annecy.sample(n=5, random_state=graine)
    print(f"Agent {graine} with 5 sales: {echantillon['prix_m2'].median():.0f}")
print()

# The same five agents, but this time each one looks at 200 sales
# If the estimates now agree with each other, sample size was the problem
for graine in [1, 2, 3, 4, 5]:
    echantillon = annecy.sample(n=200, random_state=graine)
    print(f"Agent {graine} with 200 sales: {echantillon['prix_m2'].median():.0f}")

# Conclusion: with 5 sales, estimates range from about 4,000 to 5,700 €/m2
# depending on luck. With 200 sales, they all stay close to the true median
# (5,212 €/m2). This is why only municipalities with at least 30 sales
# are used in the rankings.