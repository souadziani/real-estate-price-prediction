import sqlite3

import pandas as pd
from sklearn.model_selection import train_test_split

conn = sqlite3.connect("data/dvf.db")
logements = pd.read_sql("SELECT * FROM logements", conn)
conn.close()

# features given to the model (X = a table with several columns)
X = logements[["surface_reelle_bati", "nombre_pieces_principales", "surface_terrain"]]

# target the model must predict (y = a single column)
y = logements["valeur_fonciere"]

# Split: 80 % for training and 20 % for testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print(X_train.shape)
print(y_test.shape)
print(X_test)

# Check that the test set is truly hidden:
# True means a row is in both sets (a problem), False means it is properly hidden
print(X_train.index.isin(X_test.index))