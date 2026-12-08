import pandas as pd
import numpy as np

from sklearn.model_selection import KFold
from sklearn.metrics import r2_score, mean_squared_error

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

# -------------------------
# Models
# -------------------------

rf = RandomForestRegressor(
    n_estimators=500,
    random_state=42
)

xgb = XGBRegressor(
    n_estimators=300,
    max_depth=4,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

# -------------------------
# CV
# -------------------------

kf = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

r2_scores = []
rmse_scores = []

for train_idx, test_idx in kf.split(X):

    X_train = X.iloc[train_idx]
    X_test = X.iloc[test_idx]

    y_train = y.iloc[train_idx]
    y_test = y.iloc[test_idx]

    rf.fit(X_train, y_train)
    xgb.fit(X_train, y_train)

    rf_pred = rf.predict(X_test)
    xgb_pred = xgb.predict(X_test)

    ensemble_pred = (rf_pred + xgb_pred) / 2

    r2_scores.append(
        r2_score(y_test, ensemble_pred)
    )

    rmse_scores.append(
        np.sqrt(
            mean_squared_error(
                y_test,
                ensemble_pred
            )
        )
    )

print("\n===== RF + XGB ENSEMBLE =====")

print("\nR² scores:")
print(r2_scores)

print("\nMean R²:")
print(np.mean(r2_scores))

print("\nMean RMSE:")
print(np.mean(rmse_scores))