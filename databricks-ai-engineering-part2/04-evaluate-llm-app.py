# Databricks notebook source
%pip install -q databricks-openai
dbutils.library.restartPython()

# COMMAND ----------

import mlflow
from databricks_openai import DatabricksOpenAI
from mlflow.genai.scorers import Correctness, Guidelines, RelevanceToQuery

mlflow.openai.autolog()
mlflow.tracing.disable_notebook_display()
client = DatabricksOpenAI()
LLM = "databricks-meta-llama-3-3-70b-instruct"
PROMPT = "workspace.default.mlops_tutor_prompt"    # prompts live in Unity Catalog too

# COMMAND ----------

v1 = mlflow.genai.register_prompt(
    name=PROMPT,
    template="You are an MLOps tutor. Answer this question: {{question}}",
)
print("registered prompt version", v1.version)

# COMMAND ----------

data = [
    {"inputs": {"question": "What does MLflow autologging do?"},
     "expectations": {"expected_facts": ["it logs parameters, metrics and the model automatically"]}},
    {"inputs": {"question": "What is a model alias in Unity Catalog?"},
     "expectations": {"expected_facts": ["a name that points to one model version"]}},
    {"inputs": {"question": "Why use a canary rollout for a new model?"},
     "expectations": {"expected_facts": ["send a small share of traffic to the new model first"]}},
    {"inputs": {"question": "What is model drift?"},
     "expectations": {"expected_facts": ["model performance degrades as real-world data changes"]}},
]
scorers = [Correctness(), RelevanceToQuery(),
           Guidelines(name="short", guidelines="The response is under 50 words.")]

def app(prompt):
    def answer(question):
        r = client.chat.completions.create(model=LLM, messages=[
            {"role": "user", "content": prompt.format(question=question)}])
        return r.choices[0].message.content
    return answer

# COMMAND ----------

r1 = mlflow.genai.evaluate(data=data, predict_fn=app(v1), scorers=scorers)
r1.metrics

# COMMAND ----------

v2 = mlflow.genai.register_prompt(
    name=PROMPT,
    template=("You are an MLOps tutor. Answer in one plain sentence of at most 25 words. "
              "Question: {{question}}"),
)
r2 = mlflow.genai.evaluate(data=data, predict_fn=app(v2), scorers=scorers)
for k in r1.metrics:
    print(f"{k:<28} v1 {r1.metrics[k]:.2f}   v2 {r2.metrics[k]:.2f}")

# COMMAND ----------

v3 = mlflow.genai.register_prompt(
    name=PROMPT,
    template=("You are an MLOps tutor. Answer in at most two plain sentences, under 50 words, "
              "and keep the key technical facts. Question: {{question}}"),
)
r3 = mlflow.genai.evaluate(data=data, predict_fn=app(v3), scorers=scorers)
for k in r1.metrics:
    print(f"{k:<28} v1 {r1.metrics[k]:.2f}   v2 {r2.metrics[k]:.2f}   v3 {r3.metrics[k]:.2f}")

# COMMAND ----------

# quality gate: must pass the length rule, then the most correct wins
runs = {v1.version: r1, v2.version: r2, v3.version: r3}
passing = {v: r for v, r in runs.items() if r.metrics["short/mean"] == 1.0}
if not passing:
    raise SystemExit("no version passes the gate: production stays where it is")
best = max(passing, key=lambda v: passing[v].metrics["correctness/mean"])

mlflow.genai.set_prompt_alias(PROMPT, alias="production", version=best)
prod = mlflow.genai.load_prompt(f"prompts:/{PROMPT}@production")
print("production prompt is version", prod.version)
print(prod.template)
