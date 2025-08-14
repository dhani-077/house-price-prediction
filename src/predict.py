import mlflow
import pandas as pd

# Load model from MLflow
def load_model():
    model = mlflow.sklearn.load_model("runs:/<RUN_ID>/model")  # We'll fix this
    return model

# Better: use latest run
def get_latest_model():
    client = mlflow.tracking.MlflowClient()
    runs = client.search_runs(
        experiment_ids=mlflow.get_experiment_by_name("house_price_prediction").experiment_id,
        order_by=["start_time DESC"],
        max_results=1
    )
    run_id = runs[0].info.run_id
    model = mlflow.sklearn.load_model(f"runs:/{run_id}/model")
    return model