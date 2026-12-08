from fastapi import FastAPI
import pandas as pd
import joblib
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data
df = pd.read_csv("GWAS_ready_imputed.csv")

# Load models
rf = joblib.load("RF_model.pkl")
xgb = joblib.load("XGB_model.pkl")

genes_df = pd.read_csv("Top20_SNP_Gene_Functions_With_Mutation.csv")

# Top100 SNPs used by model
top100_snps = list(rf.feature_names_in_)

@app.get("/")
def home():
    return {
        "project": "Banana DFH Prediction System"
    }

@app.get("/samples")
def get_samples():
    return df["Canonical_ID"].tolist()

@app.get("/predict/{sample_id}")
def predict(sample_id: str):

    sample = df[df["Canonical_ID"] == sample_id]

    if len(sample) == 0:
        return {"error": "Sample not found"}

    X = sample[top100_snps]

    rf_pred = rf.predict(X)[0]
    xgb_pred = xgb.predict(X)[0]

    ensemble_pred = (rf_pred + xgb_pred) / 2

    actual_dfh = float(sample["Final_DFH"].values[0])

    return {
        "sample": sample_id,
        "actual_dfh": round(actual_dfh, 2),
        "predicted_dfh": round(float(ensemble_pred), 2),
        "error": round(abs(actual_dfh - ensemble_pred), 2)
    }
@app.get("/genes")
def get_genes():

    clean_df = genes_df.fillna("Unknown")

    return clean_df.to_dict(orient="records")
@app.get("/validation")
def get_validation():
    df = pd.read_csv("Validation_Results.csv")
    return df.to_dict(orient="records")