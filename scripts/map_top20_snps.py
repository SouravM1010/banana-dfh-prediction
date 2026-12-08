import pandas as pd
import gzip
import re

# -------------------------
# Load Top SNPs
# -------------------------

ranking = pd.read_csv("SNP_ranking.csv")

top20 = ranking.head(20)

# -------------------------
# Read genes from GFF3
# -------------------------

genes = []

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

        chrom = parts[0]
        feature = parts[2]

        if feature != "gene":
            continue

        start = int(parts[3])
        end = int(parts[4])

        attributes = parts[8]

        gene_id = "Unknown"

        for item in attributes.split(";"):
            if item.startswith("ID="):
                gene_id = item.replace("ID=", "")
                break

        genes.append([
            chrom,
            start,
            end,
            gene_id
        ])

genes = pd.DataFrame(
    genes,
    columns=[
        "Chromosome",
        "Start",
        "End",
        "Gene_ID"
    ]
)

print("Genes loaded:", len(genes))

# -------------------------
# Map SNPs
# -------------------------

results = []

for snp in top20["SNP"]:

    chrom_part, pos_part = snp.split("_")

    pos = int(pos_part)

    chrom = chrom_part.replace("c", "")

    chrom = "chr" + chrom.zfill(2)

    subset = genes[
        genes["Chromosome"] == chrom
    ]

    best_gene = None
    best_dist = 999999999

    for _, gene in subset.iterrows():

        if gene["Start"] <= pos <= gene["End"]:

            best_gene = gene["Gene_ID"]
            best_dist = 0
            break

        elif pos < gene["Start"]:

            dist = gene["Start"] - pos

        else:

            dist = pos - gene["End"]

        if dist < best_dist:

            best_dist = dist
            best_gene = gene["Gene_ID"]

    results.append([
        snp,
        chrom,
        pos,
        best_gene,
        best_dist
    ])

results = pd.DataFrame(
    results,
    columns=[
        "SNP",
        "Chromosome",
        "Position",
        "Nearest_Gene",
        "Distance"
    ]
)

results.to_csv(
    "Top20_SNP_Genes.csv",
    index=False
)

print("\nSaved:")
print("Top20_SNP_Genes.csv")

print("\nTop SNP Gene Mapping:")
print(results)