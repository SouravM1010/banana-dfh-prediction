vcf_file = "Nyines2018_upload_name_edits.vcf"

with open(vcf_file, "r") as f:

    for line in f:

        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        samples = fields[9:]

        non_missing = []

        for s in samples:
            if not s.startswith("././."):
                non_missing.append(s)

        if len(non_missing) > 0:
            print("Found SNP with genotype data:\n")

            print("FORMAT:")
            print(fields[8])

            print("\nFirst 20 non-missing genotype entries:\n")

            for x in non_missing[:20]:
                print(x)

            break