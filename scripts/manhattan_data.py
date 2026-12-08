import pandas as pd
import numpy as np
from scipy.stats import linregress

df = pd.read_csv("GWAS_ready_imputed.csv")

y = df["Final_DFH"]

results = []

snp_columns = [
    c for c in df.columns
    if c not in ["Canonical_ID", "Final_DFH"]
]

print("Testing SNPs:", len(snp_columns))

for snp in snp_columns:

    x = df[snp]

    slope, intercept, r, p, stderr = linregress(x, y)

    results.append([
        snp,
        r,
        p
    ])

results = pd.DataFrame(
    results,
    columns=[
        "SNP",
        "Correlation",
        "P_Value"
    ]
)

results["MinusLog10P"] = -np.log10(results["P_Value"])

results = results.sort_values(
    "P_Value"
)

results.to_csv(
    "Association_Results.csv",
    index=False
)

print("\nTop 20 SNPs:")
print(results.head(20))

print("\nSaved:")
print("Association_Results.csv")