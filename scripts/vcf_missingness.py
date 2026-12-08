vcf_file = "Nyines2018_upload_name_edits.vcf"

total_snps = 0
pass_missing = 0

with open(vcf_file, "r") as f:

    for line in f:

        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        alt = fields[4]

        # Skip multi-allelic SNPs
        if "," in alt:
            continue

        total_snps += 1

        samples = fields[9:]

        missing = 0

        for sample in samples:
            gt = sample.split(":")[0]

            if gt == "././.":
                missing += 1

        missing_rate = missing / len(samples)

        if missing_rate <= 0.75:
            pass_missing += 1

print("\nBi-allelic SNPs:", total_snps)
print("Pass Missingness Filter:", pass_missing)
print("Removed:", total_snps - pass_missing)