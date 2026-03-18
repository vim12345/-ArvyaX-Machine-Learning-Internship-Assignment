from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API running"}

@app.get("/predict")
def predict():
    df = pd.read_csv("outputs/predictions.csv")
    return df.head(10).to_dict(orient="records")