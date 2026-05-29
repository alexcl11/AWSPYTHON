import pandas as pd

# Creamos un Dataframe que es el objeto que almacena los datos
df = pd.read_csv('data/got.csv')
# Imprimos las 10 primeras filas
print(df.head(10))