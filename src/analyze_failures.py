
import pandas as pd

df = pd.read_csv("data/raw/ai4i2020.csv")

failure_columns = ["TWF", "HDF", "PWF", "OSF", "RNF"]

print("\n--- FAILURE MODE COUNTS ---")

for column in failure_columns:
    print(f"{column}: {df[column].sum()}")

print("\n--- MACHINE TYPE DISTRIBUTION ---")
print(df["Type"].value_counts())

print("\n--- SENSOR STATISTICS ---")
print(df.describe().round(2))
