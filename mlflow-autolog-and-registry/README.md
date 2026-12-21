# MLflow 3, Part 2: autologging, search runs and the model registry

Resources for the FutureX Skills video. Part 1: [mlflow-experiment-tracking](../mlflow-experiment-tracking/).

| File | What it is |
|---|---|
| [`mlflow-autolog-and-registry.ipynb`](mlflow-autolog-and-registry.ipynb) | The full notebook from the video, recorded on MLflow 3.18.1 |
| [`prompts.md`](prompts.md) | The prompts used to generate each cell with Gemini in Colab |

**Open in Colab:** https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/mlflow-autolog-and-registry/mlflow-autolog-and-registry.ipynb

## What you'll build
- Turn on `mlflow.sklearn.autolog()` and train four models and a grid search with no log calls for parameters or models
- See what autolog records, and log the **test** accuracy yourself (autolog only sees the training data)
- Search runs with filter strings (`IS NULL`, `LIKE`, `and`, `order_by`) and get them as a pandas DataFrame
- Load the best run's logged model and check it, then register it as `iris-classifier` with the alias `champion`
- Load `models:/iris-classifier@champion` in any app, and move the alias to a new version

## Good to know (MLflow 3)
- Autolog stays on until `mlflow.sklearn.autolog(disable=True)`
- `search_logged_models` takes `experiment_ids`, not `experiment_names`, and `order_by` takes dictionaries
- Filter strings have no `or` and no `NOT LIKE`: filter the DataFrame in pandas instead
- Stages (Staging/Production) are deprecated since MLflow 2.9: use aliases
- The logged model expects scaled inputs: in a real project, log the scaler and the model as one `Pipeline`
