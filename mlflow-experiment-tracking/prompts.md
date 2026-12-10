# Prompts: MLflow 3 experiment tracking in Google Colab

Each prompt asks Gemini in Colab for one code cell. They work the same in any AI assistant. Read every line before you run it.

The first cell is typed by hand: `!pip install -q -U mlflow scikit-learn`

**T1.** Write one code cell. Import mlflow and print the MLflow version and the tracking URI from mlflow.get_tracking_uri(). Short, no comments.

**T2.** Write one code cell. Load the iris dataset with scikit-learn, split it into train and test sets (test_size=0.25, stratify=y, random_state=42), and scale the features with StandardScaler fitted on the training set. Keep X_train_s, X_test_s, y_train, y_test and print the shapes of X_train_s and X_test_s. Short, no comments.

**T3.** Write one code cell. Set the MLflow experiment "iris-knn-lab". In a run named "knn-k5", train a KNeighborsClassifier with n_neighbors=5 on X_train_s, y_train, compute the accuracy on X_test_s, log n_neighbors with mlflow.log_param and the accuracy with mlflow.log_metric, then log the model with mlflow.sklearn.log_model(clf, name="model"). Print the accuracy. Short, no comments.

(Expected: MLflow refuses to save the KNN model with skops until you list the two trusted types from the error message: `skops_trusted_types=["sklearn.metrics._dist_metrics.EuclideanDistance64", "sklearn.neighbors._kd_tree.KDTree"]`.)

**T4.** Write one code cell. Put n_neighbors=5, test_size=0.25 and scaler="StandardScaler" in a params dict. In one MLflow run named "knn-k5-full": train a KNeighborsClassifier on X_train_s, y_train, predict X_test_s into y_pred, log the params with mlflow.log_params, log accuracy, precision, recall and f1 (average="macro") with mlflow.log_metrics, and set the tags classifier=KNN and dataset=iris. Keep the run in a variable called run and print its run_id and the metrics. Short, no comments.

**T5.** Write one code cell. Reopen the same MLflow run with mlflow.start_run(run_id=run.info.run_id). Inside it: make a confusion matrix of y_test vs y_pred with ConfusionMatrixDisplay.from_predictions and log the figure with mlflow.log_figure as "confusion_matrix.png". Then log clf with mlflow.sklearn.log_model, name="model", a signature from mlflow.models.infer_signature(X_test_s, y_pred), input_example=X_test_s[:3], and skops_trusted_types=["sklearn.metrics._dist_metrics.EuclideanDistance64", "sklearn.neighbors._kd_tree.KDTree"]. Print the model_uri and the signature. Short, no comments.

**T6.** Write one code cell. Start an MLflow tracking server in the background with subprocess.Popen on port 5000, using the same mlflow.db file. Colab shows it through a proxy inside an iframe, so pass --allowed-hosts "*", --cors-allowed-origins "*" and --x-frame-options NONE. Wait 30 seconds, then show it in this notebook with google.colab.output.serve_kernel_port_as_iframe(5000, height=800). Short, no comments.

(If the frame stays empty, the server needed longer: run `google.colab.output.serve_kernel_port_as_iframe(5000, height=800)` again in a new cell.)

**T7 (try it yourself).** Write one code cell. Log a second MLflow run named "knn-k7-distance" in the same experiment: train a KNeighborsClassifier with n_neighbors=7 and weights="distance" on X_train_s, y_train, predict X_test_s, log both settings with mlflow.log_params, and log accuracy and f1 (average="macro") with mlflow.log_metrics. Print both metrics. Short, no comments.

Results in the video (MLflow 3.18.1, scikit-learn 1.10): T2 shapes (112, 4) and (38, 4); knn-k5 accuracy 0.921 (3 virginica predicted as versicolor); macro precision 0.9375, recall 0.923, f1 0.922; knn-k7-distance accuracy 0.974, f1 0.974.
