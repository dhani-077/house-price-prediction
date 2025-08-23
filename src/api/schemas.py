from pydantic import BaseModel, Field
from typing import Optional

class CustomerData(BaseModel):
    """Customer data input schema"""
    Id: int = Field(..., ge=1, description="Unique identifier for the house")
    MSSubClass: int = Field(..., ge=20, le=190, description="Type of dwelling")
    MSZoning: str = Field(..., description="Zoning classification")
    LotFrontage: float = Field(..., ge=0, description="Linear feet of street connected to property")
    LotArea: int = Field(..., ge=0, description="Lot size in square feet")
    Street: str = Field(..., description="Type of road access")
    Alley: str = Field(..., description="Type of alley access")
    LotShape: str = Field(..., description="Shape of property")
    LandContour: str = Field(..., description="Flatness of property")
    Utilities: str = Field(..., description="Type of utilities available")
    LotConfig: str = Field(..., description="Lot configuration")
    LandSlope: str = Field(..., description="Slope of property")
    Neighborhood: str = Field(..., description="Physical location within Ames city limits")
    Condition1: str = Field(..., description="Proximity to various conditions")
    Condition2: str = Field(..., description="Proximity to various conditions (if more than one)")
    BldgType: str = Field(..., description="Type of dwelling")
    HouseStyle: str = Field(..., description="Style of dwelling")
    OverallQual: int = Field(..., ge=1, le=10, description="Overall material and finish quality")
    OverallCond: int = Field(..., ge=1, le=10, description="Overall condition rating")
    YearBuilt: int = Field(..., ge=1800, le=2025, description="Original construction year")
    YearRemodAdd: int = Field(..., ge=1800, le=2025, description="Remodel year")
    RoofStyle: str = Field(..., description="Type of roof")
    RoofMatl: str = Field(..., description="Roof material")
    Exterior1st: str = Field(..., description="Exterior covering on house")
    Exterior2nd: str = Field(..., description="Exterior covering on house (if more than one)")
    MasVnrType: str = Field(..., description="Masonry veneer type")
    MasVnrArea: float = Field(..., ge=0, description="Masonry veneer area in square feet")
    ExterQual: str = Field(..., description="Exterior material quality")
    ExterCond: str = Field(..., description="Exterior material condition")
    Foundation: str = Field(..., description="Type of foundation")
    BsmtQual: str = Field(..., description="Basement height quality")
    BsmtCond: str = Field(..., description="General condition of basement")
    BsmtExposure: str = Field(..., description="Basement exposure level")
    BsmtFinType1: str = Field(..., description="Quality of basement finished area")
    BsmtFinSF1: int = Field(..., ge=0, description="Type 1 finished square feet")
    BsmtFinType2: str = Field(..., description="Quality of second finished area (if present)")
    BsmtFinSF2: int = Field(..., ge=0, description="Type 2 finished square feet")
    BsmtUnfSF: int = Field(..., ge=0, description="Unfinished basement square feet")
    TotalBsmtSF: int = Field(..., ge=0, description="Total basement square feet")
    Heating: str = Field(..., description="Type of heating")
    HeatingQC: str = Field(..., description="Heating quality and condition")
    CentralAir: str = Field(..., description="Central air conditioning")
    Electrical: str = Field(..., description="Electrical system")
    _1stFlrSF: int = Field(..., ge=0, description="First floor square feet")
    _2ndFlrSF: int = Field(..., ge=0, description="Second floor square feet")
    LowQualFinSF: int = Field(..., ge=0, description="Low quality finished square feet")
    GrLivArea: int = Field(..., ge=0, description="Above grade living area square feet")
    BsmtFullBath: int = Field(..., ge=0, description="Basement full bathrooms")
    BsmtHalfBath: int = Field(..., ge=0, description="Basement half bathrooms")
    FullBath: int = Field(..., ge=0, description="Full bathrooms above grade")
    HalfBath: int = Field(..., ge=0, description="Half bathrooms above grade")
    BedroomAbvGr: int = Field(..., ge=0, description="Bedrooms above grade")
    KitchenAbvGr: int = Field(..., ge=0, description="Kitchens above grade")
    KitchenQual: str = Field(..., description="Kitchen quality")
    TotRmsAbvGrd: int = Field(..., ge=0, description="Total rooms above grade")
    Functional: str = Field(..., description="Home functionality rating")
    Fireplaces: int = Field(..., ge=0, description="Number of fireplaces")
    FireplaceQu: str = Field(..., description="Fireplace quality")
    GarageType: str = Field(..., description="Garage location")
    GarageYrBlt: float = Field(..., ge=1800, description="Year garage was built")
    GarageFinish: str = Field(..., description="Interior finish of garage")
    GarageCars: int = Field(..., ge=0, description="Size of garage in car capacity")
    GarageArea: int = Field(..., ge=0, description="Size of garage in square feet")
    GarageQual: str = Field(..., description="Garage quality")
    GarageCond: str = Field(..., description="Garage condition")
    PavedDrive: str = Field(..., description="Paved driveway")
    WoodDeckSF: int = Field(..., ge=0, description="Wood deck area in square feet")
    OpenPorchSF: int = Field(..., ge=0, description="Open porch area in square feet")
    EnclosedPorch: int = Field(..., ge=0, description="Enclosed porch area in square feet")
    _3SsnPorch: int = Field(..., ge=0, description="Three season porch area in square feet")
    ScreenPorch: int = Field(..., ge=0, description="Screen porch area in square feet")
    PoolArea: int = Field(..., ge=0, description="Pool area in square feet")
    PoolQC: str = Field(..., description="Pool quality")
    Fence: str = Field(..., description="Fence quality")
    MiscFeature: str = Field(..., description="Miscellaneous feature not covered elsewhere")
    MiscVal: int = Field(..., ge=0, description="Value of miscellaneous feature")
    MoSold: int = Field(..., ge=1, le=12, description="Month sold")
    YrSold: int = Field(..., ge=2006, le=2025, description="Year sold")
    SaleType: str = Field(..., description="Type of sale")
    SaleCondition: str = Field(..., description="Condition of sale")

    class Config:
        schema_extra = {
            "example": {
                "Id": 1,
                "MSSubClass": 60,
                "MSZoning": "RL",
                "LotFrontage": 65.0,
                "LotArea": 8450,
                "Street": "Pave",
                "Alley": "NA",
                "LotShape": "Reg",
                "LandContour": "Lvl",
                "Utilities": "AllPub",
                "LotConfig": "Inside",
                "LandSlope": "Gtl",
                "Neighborhood": "CollgCr",
                "Condition1": "Norm",
                "Condition2": "Norm",
                "BldgType": "1Fam",
                "HouseStyle": "2Story",
                "OverallQual": 7,
                "OverallCond": 5,
                "YearBuilt": 2003,
                "YearRemodAdd": 2003,
                "RoofStyle": "Gable",
                "RoofMatl": "CompShg",
                "Exterior1st": "VinylSd",
                "Exterior2nd": "VinylSd",
                "MasVnrType": "BrkFace",
                "MasVnrArea": 196.0,
                "ExterQual": "Gd",
                "ExterCond": "TA",
                "Foundation": "PConc",
                "BsmtQual": "Gd",
                "BsmtCond": "TA",
                "BsmtExposure": "No",
                "BsmtFinType1": "GLQ",
                "BsmtFinSF1": 706,
                "BsmtFinType2": "Unf",
                "BsmtFinSF2": 0,
                "BsmtUnfSF": 150,
                "TotalBsmtSF": 856,
                "Heating": "GasA",
                "HeatingQC": "Ex",
                "CentralAir": "Y",
                "Electrical": "SBrkr",
                "_1stFlrSF": 856,
                "_2ndFlrSF": 854,
                "LowQualFinSF": 0,
                "GrLivArea": 1710,
                "BsmtFullBath": 1,
                "BsmtHalfBath": 0,
                "FullBath": 2,
                "HalfBath": 1,
                "BedroomAbvGr": 3,
                "KitchenAbvGr": 1,
                "KitchenQual": "Gd",
                "TotRmsAbvGrd": 8,
                "Functional": "Typ",
                "Fireplaces": 0,
                "FireplaceQu": "NA",
                "GarageType": "Attchd",
                "GarageYrBlt": 2003.0,
                "GarageFinish": "RFn",
                "GarageCars": 2,
                "GarageArea": 548,
                "GarageQual": "TA",
                "GarageCond": "TA",
                "PavedDrive": "Y",
                "WoodDeckSF": 0,
                "OpenPorchSF": 61,
                "EnclosedPorch": 0,
                "_3SsnPorch": 0,
                "ScreenPorch": 0,
                "PoolArea": 0,
                "PoolQC": "NA",
                "Fence": "NA",
                "MiscFeature": "NA",
                "MiscVal": 0,
                "MoSold": 2,
                "YrSold": 2008,
                "SaleType": "WD",
                "SaleCondition": "Normal"
            }
        }

class PredictionResponse(BaseModel):
    """Prediction response schema"""
    Id: int = Field(..., ge=1, description="Unique identifier for the house")
    sale_price: float = Field(..., ge=0, description="Predicted sale price of the house")
    prediction_timestamp: str = Field(..., description="Timestamp of prediction")

class ModelInfo(BaseModel):
    """Model information schema"""
    model_version: str = Field(..., description="Model version")
    model_timestamp: str = Field(..., description="Model timestamp")
    model_metrics: dict = Field(..., description="Model metrics")