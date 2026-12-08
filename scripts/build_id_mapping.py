import pandas as pd
import re

df = pd.read_csv(
    "phenotypes.csv",
    skiprows=3
)

# ----------------------------------
# Function to find accession-style ID
# ----------------------------------
def extract_accession(text):
    if pd.isna(text):
        return None

    text = str(text)

    patterns = [
        r"\d+S[-_]\d+",
        r"\d+K[-_]\d+",
        r"\d+[-_]\d+"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return (
                match.group(0)
                .upper()
                .replace("-", "_")
            )

    return None


# ----------------------------------
# Build canonical accession
# ----------------------------------

canonical_ids = []

for _, row in df.iterrows():

    accession = extract_accession(
        row["germplasmName"]
    )

    if accession is None:
        accession = extract_accession(
            row["germplasmSynonyms"]
        )

    canonical_ids.append(accession)

df["Canonical_ID"] = canonical_ids

# ----------------------------------
# Summary
# ----------------------------------

print("Total rows:")
print(len(df))

print("\nRows with Canonical ID:")
print(df["Canonical_ID"].notna().sum())

print("\nUnique Canonical IDs:")
print(df["Canonical_ID"].nunique())

print("\nExamples:\n")

print(
    df[
        [
            "germplasmName",
            "germplasmSynonyms",
            "Canonical_ID"
        ]
    ]
    .head(30)
)

# Save
df.to_csv(
    "phenotypes_with_ids.csv",
    index=False
)

print("\nSaved:")
print("phenotypes_with_ids.csv")