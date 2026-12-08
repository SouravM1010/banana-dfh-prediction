import pandas as pd

# -------------------------
# Load phenotype file
# -------------------------
df = pd.read_csv(
    "phenotypes.csv",
    skiprows=3
)

# -------------------------
# DFH columns
# -------------------------
c1 = "Days from flowering to harvest|cycle 1|COMP:0000084"
c2 = "Days from flowering to harvest|cycle 2|COMP:0000085"
c3 = "Days from flowering to harvest|cycle 3|COMP:0000086"

# -------------------------
# Standardize accession IDs
# -------------------------
df["Accession"] = (
    df["germplasmName"]
    .astype(str)
    .str.upper()
    .str.replace("-", "_", regex=False)
)

# -------------------------
# Average replicates
# -------------------------
agg = df.groupby("Accession")[[c1, c2, c3]].mean()

# -------------------------
# Final DFH
# Mean across available cycles
# -------------------------
agg["Final_DFH"] = agg[[c1, c2, c3]].mean(axis=1)

# -------------------------
# Keep only final phenotype
# -------------------------
final_df = agg[["Final_DFH"]].reset_index()

print("Number of accessions:")
print(len(final_df))

print("\n")

print(final_df.head(20))

# Save
final_df.to_csv(
    "final_phenotype_table.csv",
    index=False
)

print("\nSaved:")
print("final_phenotype_table.csv")