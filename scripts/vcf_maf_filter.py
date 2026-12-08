from collections import Counter

vcf_file = "Nyines2018_upload_name_edits.vcf"

pass_maf = 0
total_after_missing = 0

for line in open(vcf_file):

    if line.startswith("#"):
        continue

    fields = line.strip().split("\t")

    alt = fields[4]

    # keep only bi-allelic
    if "," in alt:
        continue

    samples = fields[9:]

    # Missingness filter first
    missing = sum(
        1 for s in samples
        if s.split(":")[0] == "././."
    )

    if missing / len(samples) > 0.75:
        continue

    total_after_missing += 1

    alt_count = 0
    total_alleles = 0

    for s in samples:

        gt = s.split(":")[0]

        if gt == "././.":
            continue

        alleles = gt.split("/")

        for a in alleles:

            total_alleles += 1

            if a == "1":
                alt_count += 1

    if total_alleles == 0:
        continue

    maf = alt_count / total_alleles

    maf = min(maf, 1 - maf)

    if maf >= 0.05:
        pass_maf += 1

print("\nAfter Missingness Filter:", total_after_missing)
print("After MAF Filter:", pass_maf)
print("Removed by MAF:", total_after_missing - pass_maf)