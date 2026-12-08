import pandas as pd
import re

ranking = pd.read_csv("SNP_ranking.csv")

selected = []

last_chr = None
last_pos = None

WINDOW = 100000  # 100 kb

for _, row in ranking.iterrows():

    snp = row["SNP"]

    match = re.match(r'([A-Za-z0-9]+)_(\d+)', snp)

    if not match:
        continue

    chrom = match.group(1)
    pos = int(match.group(2))

    if chrom != last_chr:

        selected.append(row)

        last_chr = chrom
        last_pos = pos

    else:

        if abs(pos - last_pos) > WINDOW:

            selected.append(row)

            last_pos = pos

locus_panel = pd.DataFrame(selected)

print("\nSelected SNPs:")
print(len(locus_panel))

print("\nTop 20:")
print(locus_panel.head(20))

locus_panel.to_csv(
    "Locus_Pruned_SNPs.csv",
    index=False
)

print("\nSaved: Locus_Pruned_SNPs.csv")