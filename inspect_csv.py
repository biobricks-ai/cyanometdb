import pandas as pd

df = pd.read_csv("download/CyanoMetDB_V03_2024.csv", nrows=5)
print("Columns:", df.columns.tolist())
print(df.head())
