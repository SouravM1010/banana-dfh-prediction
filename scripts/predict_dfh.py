import pandas as pd
import joblib

# -------------------------
# Load Models
# -------------------------

rf = joblib.load("RF_model.pkl")
xgb = joblib.load("XGB_model.pkl")

# -------------------------
# Load SNP List
# -------------------------

snps = pd.read_csv("Top100_SNPs.csv")["SNP"].tolist()

# -------------------------
# Load Sample
# -------------------------

sample = pd.read_csv("sample_input.csv")

X = sample[snps]

# -------------------------
# Predict
# -------------------------

rf_pred = rf.predict(X)
xgb_pred = xgb.predict(X)

pred = (rf_pred + xgb_pred) / 2

# -------------------------
# Dataset Statistics
# -------------------------

dataset_mean = 147.79

for i, value in enumerate(pred):

    print("\n==========================")
    print(f"Sample {i+1}")
    print("==========================")

    print(f"\nPredicted DFH: {value:.2f} days")

    # Maturity Class
    if value < 132.98:
        category = "Early Maturity"
    elif value <= 160.83:
        category = "Medium Maturity"
    else:
        category = "Late Maturity"

    print(f"Category: {category}")

    diff = dataset_mean - value

    if diff > 0:
        print(f"Difference from Average: {abs(diff):.2f} days earlier")
    else:
        print(f"Difference from Average: {abs(diff):.2f} days later")

    print(f"Dataset Average DFH: {dataset_mean:.2f} days")