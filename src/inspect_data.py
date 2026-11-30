
import pandas as pd
print("INDUSTRIA SCRIPT STARTED!")
# Load the industrial dataset
df = pd.read_csv("data/raw/ai4i2020.csv")

# Display basic information
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- FAILURE DISTRIBUTION ---")
print(df["Machine failure"].value_counts())
