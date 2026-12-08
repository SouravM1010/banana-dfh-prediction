import pandas as pd

# Load full dataset
data = pd.read_csv("GWAS_ready_imputed.csv")

# Load SNP list
snps = pd.read_csv("Top100_SNPs.csv")["SNP"].tolist()

# Take first sample
sample = data[snps].head(1)

sample.to_csv(
    "sample_input.csv",
    index=False
)

print("Saved:")
print("sample_input.csv")