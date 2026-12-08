import pandas as pd

# Load candidate genes
genes = pd.read_csv("Top20_SNP_Gene_Functions.csv")

# Load SNP list
target_snps = set(genes["SNP"])

mutations = {}

with open("Nyines2018_upload_name_edits.vcf", "r") as f:

    for line in f:

        if line.startswith("#"):
            continue

        parts = line.strip().split("\t")

        snp_id = parts[2]

        # Handle c08_xxx vs 08_xxx naming
        normalized_id = snp_id

        if normalized_id.startswith("0"):
            alt_id = "c" + normalized_id
        else:
            alt_id = normalized_id

        if normalized_id in target_snps or alt_id in target_snps:

            ref = parts[3]
            alt = parts[4]

            mutation = f"{ref}→{alt}"

            mutations[normalized_id] = mutation
            mutations[alt_id] = mutation

# Add mutation column
genes["Mutation"] = genes["SNP"].map(mutations)

genes["Mutation"] = genes["Mutation"].fillna("Not Found")

genes.to_csv(
    "Top20_SNP_Gene_Functions_With_Mutations.csv",
    index=False
)

print("\nMutations found:")
print(genes[["SNP", "Mutation"]])

print("\nSaved:")
print("Top20_SNP_Gene_Functions_With_Mutations.csv")