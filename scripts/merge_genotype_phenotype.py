import pandas as pd

geno = pd.read_csv(
    "dosage_matrix.csv",
    index_col=0
)

pheno = pd.read_csv(
    "GWAS_Phenotype.csv"
)

pheno = pheno.dropna(
    subset=["Final_DFH"]
)

merged = pheno.merge(
    geno,
    left_on="Canonical_ID",
    right_index=True,
    how="inner"
)

print("\nMerged Shape:")
print(merged.shape)

print("\nSamples:")
print(len(merged))

print("\nFirst 5 rows:")
print(merged.iloc[:5, :5])

merged.to_csv(
    "GWAS_ready_dataset.csv",
    index=False
)

print("\nSaved:")
print("GWAS_ready_dataset.csv")