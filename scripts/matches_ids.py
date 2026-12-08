import pandas as pd

# -------------------------
# Load phenotype data
# -------------------------
df = pd.read_csv(
    "phenotypes.csv",
    skiprows=3
)

# -------------------------
# Collect phenotype IDs
# -------------------------
pheno_ids = set()

# germplasmName
for x in df["germplasmName"].dropna():
    pheno_ids.add(str(x).strip().upper().replace("-", "_"))

# germplasmSynonyms
for syn in df["germplasmSynonyms"].dropna():
    for item in str(syn).split(","):
        pheno_ids.add(
            item.strip().upper().replace("-", "_")
        )

# -------------------------
# Extract VCF sample IDs
# -------------------------
vcf_ids = []

with open("Nyines2018_upload_name_edits.vcf", "r") as f:
    for line in f:
        if line.startswith("#CHROM"):
            vcf_ids = line.strip().split("\t")[9:]
            break

vcf_ids = [
    x.strip().upper().replace("-", "_")
    for x in vcf_ids
]

# -------------------------
# Find matches
# -------------------------
matches = sorted(set(vcf_ids) & pheno_ids)

print("=" * 50)
print("VCF Samples")
print("=" * 50)
print(len(vcf_ids))

print("\n")

print("=" * 50)
print("Matched Samples")
print("=" * 50)
print(len(matches))

print("\n")

print("=" * 50)
print("Match Rate")
print("=" * 50)
print(f"{100 * len(matches) / len(vcf_ids):.2f}%")

print("\n")

print("=" * 50)
print("First 30 Matches")
print("=" * 50)

for m in matches[:30]:
    print(m)