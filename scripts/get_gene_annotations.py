import pandas as pd
import gzip

# -------------------------
# Load mapped genes
# -------------------------

mapping = pd.read_csv("Top20_SNP_Genes.csv")

gene_ids = set(
    mapping["Nearest_Gene"]
    .dropna()
    .astype(str)
)

print("Genes to search:", len(gene_ids))

# -------------------------
# Extract annotations
# -------------------------

annotations = {}

with gzip.open(
    r"C:\Users\Sourav\Downloads\Musa_acuminata_subsp_malaccensis.gff3.gz",
    "rt"
) as f:

    for line in f:

        if line.startswith("#"):
            continue

        parts = line.strip().split("\t")

        if len(parts) < 9:
            continue

        if parts[2] != "gene":
            continue

        attributes = parts[8]

        gene_id = None
        note = "No annotation found"

        for item in attributes.split(";"):

            if item.startswith("ID="):
                gene_id = item.replace("ID=", "")

            if item.startswith("Note="):
                note = item.replace("Note=", "")

        if gene_id in gene_ids:

            annotations[gene_id] = note

# -------------------------
# Add annotations
# -------------------------

mapping["Gene_Function"] = mapping["Nearest_Gene"].map(
    annotations
)

mapping.to_csv(
    "Top20_SNP_Gene_Functions.csv",
    index=False
)

print("\nSaved:")
print("Top20_SNP_Gene_Functions.csv")

print("\nResults:\n")
print(
    mapping[
        [
            "SNP",
            "Nearest_Gene",
            "Gene_Function"
        ]
    ]
)