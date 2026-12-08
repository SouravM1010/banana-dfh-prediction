import pandas as pd

df = pd.read_csv("GWAS_ready_dataset.csv")

print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nMissing DFH:")
print(df["Final_DFH"].isna().sum())

print("\nMissing SNP values:")
print(df.iloc[:, 2:].isna().sum().sum())