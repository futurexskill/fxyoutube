# MLflow 3: track machine learning experiments in Google Colab

Resources for the FutureX Skills video on MLflow experiment tracking.

| File | What it is |
|---|---|
| [`mlflow-experiment-tracking.ipynb`](mlflow-experiment-tracking.ipynb) | The full notebook from the video, tested end to end on MLflow 3.18 |
| [`prompts.md`](prompts.md) | The seven prompts (T1–T7) used to generate the code with Gemini in Colab |

**Open in Colab:** https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/mlflow-experiment-tracking/mlflow-experiment-tracking.ipynb

## What you'll build
- Log parameters, metrics and tags for a scikit-learn model (KNN on iris)
- Fix the MLflow 3 *skops* error when saving the model (trusted types) and the old `artifact_path` argument
- Log a confusion-matrix chart and the model with a signature and input example
- Open the MLflow UI inside Colab, explore runs, artifacts and logged models, and compare two runs

## MLflow 3 changes that break older tutorials
- Runs are stored in `mlflow.db` (SQLite), not an `mlruns` folder
- `log_model(..., name="model")` replaces `artifact_path="model"`
- scikit-learn models are saved with skops by default: pass `skops_trusted_types` or `serialization_format="cloudpickle"`
- `run.info.run_uuid` is gone: use `run.info.run_id`
- The server needs `--allowed-hosts`, `--cors-allowed-origins` and `--x-frame-options NONE` to show inside Colab
