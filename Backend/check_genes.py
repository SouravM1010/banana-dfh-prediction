import pandas as pd

df = pd.read_csv("Top20_SNP_Gene_Functions.csv")

print(df.isna().sum())

print("\nRows with missing values:")
print(df[df.isna().any(axis=1)])