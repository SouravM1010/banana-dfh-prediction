import pandas as pd
import numpy as np

from xgboost import XGBRegressor
from sklearn.model_selection import KFold, cross_val_score

data = pd.read_csv("GWAS_ready_imputed.csv")
ranking = pd.read_csv("SNP_ranking.csv")

top_snps = ranking["SNP"].head(100).tolist()

X = data[top_snps]
y = data["Final_DFH"]

configs = [
    {"max_depth":3, "n_estimators":200},
    {"max_depth":4, "n_estimators":300},
    {"max_depth":5, "n_estimators":500},
    {"max_depth":6, "n_estimators":500},
]

cv = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

print("\n===== XGB TUNING =====\n")

for cfg in configs:

    model = XGBRegressor(
        max_depth=cfg["max_depth"],
        n_estimators=cfg["n_estimators"],
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )

    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="r2"
    )

    print(
        f"Depth={cfg['max_depth']} "
        f"Trees={cfg['n_estimators']} "
        f"R²={scores.mean():.4f}"
    )