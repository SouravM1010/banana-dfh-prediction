import pandas as pd
from scipy.stats import pearsonr

df = pd.read_csv("GWAS_ready_imputed.csv")

target = df["Final_DFH"]

results = []

snp_cols = df.columns[2:]

for i, snp in enumerate(snp_cols):

    r, p = pearsonr(df[snp], target)

    results.append([snp, r, p])

    if (i + 1) % 1000 == 0:
        print(f"Processed {i+1} SNPs")

results = pd.DataFrame(
    results,
    columns=["SNP", "Correlation", "P_Value"]
)

results = results.sort_values(
    "P_Value"
)

results.to_csv(
    "SNP_ranking.csv",
    index=False
)

print("\nTop 20 SNPs:")
print(results.head(20))

print("\nSaved:")
print("SNP_ranking.csv")