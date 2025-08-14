from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

from src.predict import get_latest_model

app = FastAPI(title="House Price Prediction")

# Load model once at startup
model = get_latest_model()

class HouseData(BaseModel):
    LotArea: int
    YearBuilt: int
    FirstFlrSF: int
    SecondFlrSF: int
    TotRmsAbvGrd: int
    GarageCars: int
    TotalBsmtSF: float
    MSZoning: str
    HouseStyle: str
    Neighborhood: str
    ExterQual: str
    KitchenQual: str

@app.post("/predict")
def predict_price(house: HouseData):
    # Convert input to DataFrame
    data = pd.DataFrame([house.dict()])
    data.columns = [
        'LotArea', 'YearBuilt', '1stFlrSF', '2ndFlrSF', 'TotRmsAbvGrd',
        'GarageCars', 'TotalBsmtSF', 'MSZoning', 'HouseStyle',
        'Neighborhood', 'ExterQual', 'KitchenQual'
    ]

    # Predict
    prediction = model.predict(data)[0]
    return {"predicted_price": round(prediction, 2)}