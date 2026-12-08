import pandas as pd

# Load files
ranking = pd.read_csv("SNP_ranking.csv")
ld_pairs = pd.read_csv("High_LD_Pairs.csv")

# Start with top 100 SNPs
top100 = ranking.head(100)

keep = set(top100["SNP"])
remove = set()

# Quick lookup of p-values
pvals = dict(zip(ranking["SNP"], ranking["P_Value"]))

for _, row in ld_pairs.iterrows():

    snp1 = row["SNP1"]
    snp2 = row["SNP2"]

    if snp1 in remove or snp2 in remove:
        continue

    # Keep SNP with smaller p-value
    if pvals[snp1] <= pvals[snp2]:
        remove.add(snp2)
    else:
        remove.add(snp1)

pruned = [snp for snp in top100["SNP"] if snp not in remove]

print("Original SNPs:", len(top100))
print("Removed SNPs:", len(remove))
print("Remaining SNPs:", len(pruned))

pd.DataFrame({"SNP": pruned}).to_csv(
    "LD_Pruned_SNPs.csv",
    index=False
)

print("\nSaved:")
print("LD_Pruned_SNPs.csv")