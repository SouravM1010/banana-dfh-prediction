vcf_file = "Nyines2018_upload_name_edits.vcf"

biallelic = 0
multiallelic = 0

with open(vcf_file, "r") as f:

    for line in f:

        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        alt = fields[4]

        if "," in alt:
            multiallelic += 1
        else:
            biallelic += 1

print("\nBi-allelic SNPs:", biallelic)
print("Multi-allelic SNPs:", multiallelic)