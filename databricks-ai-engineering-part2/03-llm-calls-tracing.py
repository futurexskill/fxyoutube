# Databricks notebook source
%pip install -q databricks-openai
dbutils.library.restartPython()

# COMMAND ----------

import mlflow
from databricks_openai import DatabricksOpenAI

mlflow.openai.autolog()          # trace every LLM call
client = DatabricksOpenAI()      # hosted models in this workspace, no API key to manage
print("MLflow", mlflow.__version__)

# COMMAND ----------

r = client.chat.completions.create(
    model="databricks-meta-llama-3-3-70b-instruct",
    messages=[{"role": "user", "content": "Explain model drift to a new ML engineer, in two sentences."}],
)
print(r.choices[0].message.content)

# COMMAND ----------

import time

question = "What is the difference between a model version and a model alias? Two sentences."
for model in ["databricks-meta-llama-3-3-70b-instruct", "databricks-gpt-oss-120b"]:
    start = time.time()
    r = client.chat.completions.create(model=model, messages=[{"role": "user", "content": question}])
    print(f"{model}\n  {time.time() - start:.1f} s, {r.usage.total_tokens} tokens\n  {r.choices[0].message.content}\n")
