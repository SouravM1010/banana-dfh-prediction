import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

# -------------------------
# Load Data
# -------------------------

data = pd.read_csv("GWAS_ready_imputed.csv")

ranking = pd.read_csv("SNP_ranking.csv")

snps = ranking.head(100)["SNP"].tolist()

X = data[snps]

y = data["Final_DFH"]

print("Samples:", len(X))
print("SNPs:", len(snps))

# -------------------------
# Train RF
# -------------------------

rf = RandomForestRegressor(
    n_estimators=500,
    random_state=42
)

rf.fit(X, y)

# -------------------------
# Train XGB
# -------------------------

xgb = XGBRegressor(
    n_estimators=300,
    max_depth=4,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

xgb.fit(X, y)

# -------------------------
# Save Models
# -------------------------

joblib.dump(
    rf,
    "RF_model.pkl"
)

joblib.dump(
    xgb,
    "XGB_model.pkl"
)

# -------------------------
# Save SNP List
# -------------------------

pd.DataFrame({
    "SNP": snps
}).to_csv(
    "Top100_SNPs.csv",
    index=False
)

print("\nSaved:")
print("RF_model.pkl")
print("XGB_model.pkl")
print("Top100_SNPs.csv")