# Prompts used in the video (Gemini in Colab), one per notebook cell

In Colab: click **generate** in an empty cell (or the Gemini button), paste the prompt, then **Accept** (not Accept & Run), read the code, run it.
The same prompts work in any AI assistant (ChatGPT, Databricks Assistant…).
The notebook already has the scaled iris data (X_train_s, X_test_s, y_train, y_test) from the earlier cells.

1. Write one code cell. Set the MLflow experiment "iris-knn-lab". Put n_neighbors=5, test_size=0.25 and scaler="StandardScaler" in a params dict. In one run named "knn-k5-full": train a KNeighborsClassifier on X_train_s, y_train, predict X_test_s into y_pred, log the params with mlflow.log_params, log accuracy, precision, recall and f1 (average="macro") with mlflow.log_metrics, and set the tags classifier=KNN and dataset=iris. Keep the run in a variable called run and print its run_id. Short, no comments.

2. Write one code cell. Reopen the same MLflow run with mlflow.start_run(run_id=run.info.run_id). Inside it: make a confusion matrix of y_test vs y_pred with ConfusionMatrixDisplay.from_predictions and log the figure with mlflow.log_figure as "confusion_matrix.png". Then log clf with mlflow.sklearn.log_model, name="model", a signature from mlflow.models.infer_signature(X_test_s, y_pred), input_example=X_test_s[:3], and skops_trusted_types=["sklearn.metrics._dist_metrics.EuclideanDistance64", "sklearn.neighbors._kd_tree.KDTree"]. Print the model_uri and the signature. Short, no comments.

   Note: Gemini wrote `artifact_path="model"`, the MLflow 2 name. In MLflow 3 it is `name="model"` (artifact_path is deprecated). Fixed by hand before running.

3. Write one code cell. Start an MLflow 3 tracking server in the background with subprocess.Popen on port 5000. Colab shows it through a proxy inside an iframe, so pass --allowed-hosts "*", --cors-allowed-origins "*" and --x-frame-options NONE. Wait 20 seconds, then show it in this notebook with google.colab.output.serve_kernel_port_as_iframe(5000, height=800). Short, no comments.

   Note: on the first start the server took longer than 20 s and the frame stayed empty. Fix: run `google.colab.output.serve_kernel_port_as_iframe(5000, height=800)` again in a new cell.

4. Try it yourself: Write one code cell. Log a second MLflow run named "knn-k7-distance" in the same experiment: train a KNeighborsClassifier with n_neighbors=7 and weights="distance" on X_train_s, y_train, predict X_test_s, log both settings with mlflow.log_params, and log accuracy and f1 (average="macro") with mlflow.log_metrics. Print both metrics. Short, no comments.

   Result in the recording: accuracy 0.9737, f1 0.9717, identical to knn-k5-full. In the UI: Runs → tick both → Compare.
