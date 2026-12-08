import pandas as pd

df = pd.read_csv("Top100_SNP_Genes.csv")

print(df["Nearest_Gene"].value_counts().head(30))