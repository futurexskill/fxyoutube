# Databricks notebook source
import logging
import mlflow
import pandas as pd
from mlflow import MlflowClient
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

mlflow.set_registry_uri("databricks-uc")      # models live in Unity Catalog
MODEL = "workspace.default.CustomerPurchasePredictionModel"
client = MlflowClient()
logging.getLogger("pyspark").setLevel(logging.ERROR)   # hide Spark session notices
print("MLflow", mlflow.__version__)

# COMMAND ----------

df = pd.read_csv("https://github.com/futurexskill/ml-model-deployment/raw/main/storepurchasedata_large.csv")
X = df[["Age", "Salary"]].astype(float)
y = df["Purchased"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(df.shape, "test rows:", len(X_test))

# COMMAND ----------

from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

mlflow.sklearn.autolog()
with mlflow.start_run(run_name="challenger_knn") as run:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)).fit(X_train, y_train)
    mlflow.log_metric("test_accuracy", accuracy_score(y_test, knn.predict(X_test)))

challenger = mlflow.register_model(f"models:/{mlflow.last_logged_model().model_id}", MODEL).version
client.set_registered_model_alias(MODEL, "challenger", challenger)
print("challenger is version", challenger)

# COMMAND ----------

for alias in ("champion", "challenger"):
    version = client.get_model_version_by_alias(MODEL, alias).version
    m = mlflow.pyfunc.load_model(f"models:/{MODEL}@{alias}")
    print(f"{alias:<10}  version {version}  accuracy {accuracy_score(y_test, m.predict(X_test)):.3f}")

# COMMAND ----------

old = client.get_model_version_by_alias(MODEL, "champion").version
client.set_registered_model_alias(MODEL, "champion", challenger)
client.delete_registered_model_alias(MODEL, "challenger")
print(f"champion moved: version {old} -> version {challenger}")
print(f"rollback = one line: client.set_registered_model_alias(MODEL, 'champion', {old})")
