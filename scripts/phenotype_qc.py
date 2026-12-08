import pandas as pd

df = pd.read_csv("GWAS_Phenotype.csv")

print("Rows:")
print(len(df))

print("\nMissing DFH:")
print(df["Final_DFH"].isna().sum())

df = df.dropna(subset=["Final_DFH"])

print("\nUsable Accessions:")
print(len(df))

print("\nMean DFH:")
print(df["Final_DFH"].mean())

print("\nStd DFH:")
print(df["Final_DFH"].std())

print("\nMinimum DFH:")
print(df["Final_DFH"].min())

print("\nMaximum DFH:")
print(df["Final_DFH"].max())

print("\nSummary:")
print(df["Final_DFH"].describe())