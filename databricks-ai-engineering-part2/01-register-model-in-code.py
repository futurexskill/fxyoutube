# Databricks notebook source
import mlflow
import pandas as pd
from mlflow import MlflowClient
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

mlflow.set_registry_uri("databricks-uc")      # models live in Unity Catalog
MODEL = "workspace.default.CustomerPurchasePredictionModel"
client = MlflowClient()
print("MLflow", mlflow.__version__)

# COMMAND ----------

df = pd.read_csv("https://github.com/futurexskill/ml-model-deployment/raw/main/storepurchasedata_large.csv")
X = df[["Age", "Salary"]].astype(float)
y = df["Purchased"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(df.shape, "test rows:", len(X_test))

# COMMAND ----------

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

mlflow.sklearn.autolog()
with mlflow.start_run(run_name="baseline_logreg") as run:
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    mlflow.log_metric("test_accuracy", acc)
print(f"baseline test accuracy: {acc:.3f}")

# COMMAND ----------

mv = mlflow.register_model(f"runs:/{run.info.run_id}/model", MODEL)
print("registered version", mv.version)

# COMMAND ----------

client.set_registered_model_alias(MODEL, "champion", mv.version)
champion = mlflow.pyfunc.load_model(f"models:/{MODEL}@champion")

new_customers = pd.DataFrame({"Age": [30.0, 45.0], "Salary": [50000.0, 90000.0]})
print(champion.predict(new_customers))
