import pandas as pd

# -------------------------
# Load phenotype file
# -------------------------
df = pd.read_csv(
    "phenotypes_with_ids.csv"
)

# -------------------------
# Load VCF IDs
# -------------------------
vcf_ids = []

with open("Nyines2018_upload_name_edits.vcf", "r") as f:
    for line in f:
        if line.startswith("#CHROM"):
            vcf_ids = [
                x.strip().upper().replace("-", "_")
                for x in line.strip().split("\t")[9:]
            ]
            break

vcf_ids = set(vcf_ids)

# -------------------------
# DFH columns
# -------------------------
c1 = "Days from flowering to harvest|cycle 1|COMP:0000084"
c2 = "Days from flowering to harvest|cycle 2|COMP:0000085"
c3 = "Days from flowering to harvest|cycle 3|COMP:0000086"

# -------------------------
# Keep only rows with Canonical_ID
# -------------------------
df = df[df["Canonical_ID"].notna()].copy()

# -------------------------
# Keep only VCF-overlapping IDs
# -------------------------
df = df[df["Canonical_ID"].isin(vcf_ids)].copy()

# -------------------------
# Aggregate replicates
# -------------------------
agg = (
    df.groupby("Canonical_ID")[[c1, c2, c3]]
    .mean()
)

# -------------------------
# Final DFH
# -------------------------
agg["Final_DFH"] = agg[[c1, c2, c3]].mean(axis=1)

# -------------------------
# Final table
# -------------------------
final_df = agg[["Final_DFH"]].reset_index()

print("Number of GWAS accessions:")
print(len(final_df))

print("\n")

print(final_df.head(20))

# Save
final_df.to_csv(
    "GWAS_Phenotype.csv",
    index=False
)

print("\nSaved:")
print("GWAS_Phenotype.csv")