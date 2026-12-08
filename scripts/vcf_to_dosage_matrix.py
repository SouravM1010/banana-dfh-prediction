import pandas as pd

vcf_file = "Nyines2018_upload_name_edits.vcf"

dosage_map = {
    "0/0/0": 0,
    "0/0/1": 1,
    "0/1/1": 2,
    "1/1/1": 3,
    "././.": None
}

samples = []
data = {}
kept_snps = 0

with open(vcf_file, "r") as f:

    for line in f:

        if line.startswith("##"):
            continue

        if line.startswith("#CHROM"):
            header = line.strip().split("\t")
            samples = header[9:]
            continue

        fields = line.strip().split("\t")

        alt = fields[4]

        # Keep only bi-allelic SNPs
        if "," in alt:
            continue

        genotypes = fields[9:]

        # Missingness filter
        missing = sum(
            1 for g in genotypes
            if g.split(":")[0] == "././."
        )

        if missing / len(genotypes) > 0.75:
            continue

        # MAF filter
        alt_count = 0
        total_alleles = 0

        for g in genotypes:

            gt = g.split(":")[0]

            if gt == "././.":
                continue

            for allele in gt.split("/"):

                total_alleles += 1

                if allele == "1":
                    alt_count += 1

        if total_alleles == 0:
            continue

        maf = alt_count / total_alleles
        maf = min(maf, 1 - maf)

        if maf < 0.05:
            continue

        snp_id = fields[2]

        values = []

        for g in genotypes:

            gt = g.split(":")[0]

            values.append(
                dosage_map.get(gt, None)
            )

        data[snp_id] = values
        kept_snps += 1

        if kept_snps % 1000 == 0:
            print(f"Processed {kept_snps} SNPs")

df = pd.DataFrame(data, index=samples)

df.index.name = "SampleID"

df.to_csv("dosage_matrix.csv")

print("\nSaved: dosage_matrix.csv")
print("Shape:", df.shape)