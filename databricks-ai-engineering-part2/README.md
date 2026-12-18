# Databricks AI Engineering, Part 2: Unity Catalog, model aliases, LLM tracing and LLM judges

Notebooks for the four labs in the FutureX Skills video. Tested on the Databricks Free Edition (serverless compute,
MLflow 3.12) in December 2026. Free to use.

Each lab comes as a notebook (`.ipynb`) and as a Databricks source file (`.py`); import either one. The cells are the
ones run in the video.

## Before you start
- A Databricks Free Edition workspace (free sign-up at databricks.com). Serverless compute is selected for you.
- Run the labs in order: lab 2 uses the `champion` alias that lab 1 creates.
- The model lives in Unity Catalog as `workspace.default.CustomerPurchasePredictionModel`, and the lab 4 prompt as
  `workspace.default.mlops_tutor_prompt`. The data is a public CSV of customers (Age, Salary, Purchased).

## Import a notebook
Workspace → your home folder → ⋮ → **Import** → File → choose the `.ipynb` (or `.py`) → Import. Open it, attach
**Serverless**, and run the cells one by one (Shift+Enter).

## Lab 1: register a model in code (`01-register-model-in-code`)
1. Cell 1: point MLflow at Unity Catalog (`databricks-uc`) and set the model name.
2. Cell 2: load the CSV and split it (20 % test).
3. Cell 3: train `baseline_logreg` (StandardScaler + LogisticRegression) with autologging; prints the test accuracy.
4. Cell 4: `mlflow.register_model(...)` registers it as a new version.
5. Cell 5: set the `champion` alias on that version, load the model by alias and predict two new customers.

## Lab 2: champion vs challenger (`02-champion-vs-challenger`)
1. Cells 1-2: same setup and data as lab 1.
2. Cell 3: train a KNN `challenger_knn`, register it and give it the `challenger` alias.
3. Cell 4: load both aliases and compare their test accuracy.
4. Cell 5: promote: move `champion` to the challenger's version and remove the `challenger` alias. Rolling back is one
   line: point `champion` at the old version again (the cell prints it).

## Lab 3: call hosted LLMs and trace them (`03-llm-calls-tracing`)
1. Cell 1: `%pip install databricks-openai`, then restart Python.
2. Cell 2: `mlflow.openai.autolog()` traces every call; `DatabricksOpenAI()` uses the workspace's hosted models, no API
   key needed.
3. Cell 3: one chat call to `databricks-meta-llama-3-3-70b-instruct`.
4. Cell 4: the same question to two models, with time and tokens. Open **Experiments** → the notebook's experiment →
   **Traces** to see each call.

## Lab 4: evaluate an LLM app with LLM judges (`04-evaluate-llm-app`)
1. Cell 1: `%pip install databricks-openai`, then restart Python.
2. Cell 2: tracing, the hosted LLM and the judges' imports (Correctness, RelevanceToQuery, Guidelines).
3. Cell 3: register prompt version 1 in Unity Catalog (`workspace.default.mlops_tutor_prompt`).
4. Cell 4: four questions with expected facts, the three judges (including a "short" guideline: under 50 words) and a
   small app that answers with a given prompt version.
5. Cell 5: evaluate prompt v1 and show its scores.
6. Cells 6-7: register v2 (one short sentence) and v3 (two sentences, keep the facts), evaluate both and compare the
   scores side by side.
7. Cell 8: the quality gate: only versions that pass the length rule qualify; the most correct one gets the
   `production` alias, and the app loads the prompt by that alias.

## Cost and clean-up
The Free Edition has no charges. To tidy up: Catalog → workspace → default → delete the model and the prompt, and
delete the experiments under **Experiments**.
