import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
import os
from src.models import get_model_and_preprocessor

# Set MLflow tracking
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("house_price_prediction")

def train():
    # Load data
    df = pd.read_csv("data/train.csv")
    X = df.drop(columns=["Id", "SalePrice"])
    y = df["SalePrice"]

    # Use only selected features
    model, features = get_model_and_preprocessor()
    X = X[features]

    # Split
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    # MLflow logging
    with mlflow.start_run():
        # Log parameters
        mlflow.log_param("model_type", "RandomForest")
        mlflow.log_param("n_estimators", 100)
        mlflow.log_param("features", features)

        # Train
        model.fit(X_train, y_train)
        score = model.score(X_val, y_val)

        # Log metric
        mlflow.log_metric("r2_score", score)

        # Log model
        mlflow.sklearn.log_model(model, "model")

        print(f"Model trained with R²: {score:.3f}")
        print("Model saved in MLflow")

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    train()