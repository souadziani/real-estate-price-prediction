import sqlite3

import pandas as pd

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