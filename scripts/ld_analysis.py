import pandas as pd
import numpy as np

# Load data
data = pd.read_csv("GWAS_ready_imputed.csv")
ranking = pd.read_csv("SNP_ranking.csv")

top_snps = ranking["SNP"].head(100).tolist()

X = data[top_snps]

# SNP-SNP correlation matrix
corr_matrix = X.corr()

corr_matrix.to_csv("Top100_LD_Correlation.csv")

print("Saved:")
print("Top100_LD_Correlation.csv")

# Find highly correlated SNP pairs
threshold = 0.8

pairs = []

for i in range(len(top_snps)):
    for j in range(i + 1, len(top_snps)):

        corr = corr_matrix.iloc[i, j]

        if abs(corr) >= threshold:

            pairs.append([
                top_snps[i],
                top_snps[j],
                corr
            ])

pairs = pd.DataFrame(
    pairs,
    columns=["SNP1", "SNP2", "Correlation"]
)

pairs = pairs.sort_values(
    by="Correlation",
    key=abs,
    ascending=False
)

pairs.to_csv(
    "High_LD_Pairs.csv",
    index=False
)

print("\nHigh LD pairs:")
print(len(pairs))

print("\nTop 20:")
print(pairs.head(20))