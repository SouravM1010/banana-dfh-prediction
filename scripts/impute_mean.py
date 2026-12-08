import pandas as pd

df = pd.read_csv("GWAS_ready_dataset.csv")

snp_cols = df.columns[2:]   # skip Canonical_ID and Final_DFH

df[snp_cols] = df[snp_cols].apply(
    lambda col: col.fillna(col.mean())
)

print("Remaining missing values:")
print(df[snp_cols].isna().sum().sum())

df.to_csv(
    "GWAS_ready_imputed.csv",
    index=False
)

print("\nSaved:")
print("GWAS_ready_imputed.csv")