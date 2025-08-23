from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mlflow
import pandas as pd
import numpy as np
from src.utils.logger import default_logger as logger
from src.data.data_processor import DataProcessor

app = FastAPI(title="House Price Prediction API")

class PricePredictionRequest(BaseModel):
    """House price prediction request model"""
    Id: int
    MSSubClass: int
    MSZoning: str
    LotFrontage: float
    LotArea: int
    Street: str
    Alley: str
    LotShape: str
    LandContour: str
    Utilities: str
    LotConfig: str
    LandSlope: str
    Neighborhood: str
    Condition1: str
    Condition2: str
    BldgType: str
    HouseStyle: str
    OverallQual: int
    OverallCond: int
    YearBuilt: int
    YearRemodAdd: int
    RoofStyle: str
    RoofMatl: str
    Exterior1st: str
    Exterior2nd: str
    MasVnrType: str
    MasVnrArea: float
    ExterQual: str
    ExterCond: str
    Foundation: str
    BsmtQual: str
    BsmtCond: str
    BsmtExposure: str
    BsmtFinType1: str
    BsmtFinSF1: int
    BsmtFinType2: str
    BsmtFinSF2: int
    BsmtUnfSF: int
    TotalBsmtSF: int
    Heating: str
    HeatingQC: str
    CentralAir: str
    Electrical: str
    _1stFlrSF: int
    _2ndFlrSF: int
    LowQualFinSF: int
    GrLivArea: int
    BsmtFullBath: int
    BsmtHalfBath: int
    FullBath: int
    HalfBath: int
    BedroomAbvGr: int
    KitchenAbvGr: int
    KitchenQual: str
    TotRmsAbvGrd: int
    Functional: str
    Fireplaces: int
    FireplaceQu: str
    GarageType: str
    GarageYrBlt: float
    GarageFinish: str
    GarageCars: int
    GarageArea: int
    GarageQual: str
    GarageCond: str
    PavedDrive: str
    WoodDeckSF: int
    OpenPorchSF: int
    EnclosedPorch: int
    _3SsnPorch: int
    ScreenPorch: int
    PoolArea: int
    PoolQC: str
    Fence: str
    MiscFeature: str
    MiscVal: int
    MoSold: int
    YrSold: int
    SaleType: str
    SaleCondition: str

class PricePredictionResponse(BaseModel):
    """Price prediction response model"""
    Id: str
    sale_price: float

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    global model, preprocessor
    try:
        logger.info("Loading best model from MLflow")
        
        # Set MLflow tracking URI
        mlflow.set_tracking_uri('sqlite:///mlflow.db')
        
        # Load the best model (you should implement logic to select best model)
        model = mlflow.pyfunc.load_model(
            model_uri="models:/house_price_gradient_boosting/Production"
        )
        
        # Initialize preprocessor
        preprocessor = DataProcessor()
        logger.info("Model and preprocessor loaded successfully")
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        raise

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "House Price Prediction API"}

@app.post("/predict", response_model=PricePredictionResponse)
async def predict(request: PricePredictionRequest):
    """
    Make churn prediction
    
    Args:
        request: Prediction request
        
    Returns:
        Prediction response
    """
    try:
        logger.info(f"Received prediction request for customer: {request.Id}")
        
        # Convert request to DataFrame
        data = pd.DataFrame([request.dict()])
        
        # Preprocess data
        processed_data = preprocessor.preprocess(data, training=False)
        
        # Make prediction
        sale_price = model.predict(processed_data)[0]
        
        response = PricePredictionResponse(
            Id=request.Id,
            sale_price=float(sale_price)
        )
        
        logger.info(f"Prediction completed for customer: {request.Id}")
        return response
    except Exception as e:
        logger.error(f"Error making prediction: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}