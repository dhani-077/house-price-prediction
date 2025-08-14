from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor

def get_model_and_preprocessor():
    # Select features
    numeric_features = ['LotArea', 'YearBuilt', '1stFlrSF', '2ndFlrSF', 'TotRmsAbvGrd', 'GarageCars', 'TotalBsmtSF']
    categorical_features = ['MSZoning', 'HouseStyle', 'Neighborhood', 'ExterQual', 'KitchenQual']

    # Preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', SimpleImputer(strategy='median'), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features),
        ])

    # Full pipeline
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=100, random_state=42))
    ])

    return model, numeric_features + categorical_features