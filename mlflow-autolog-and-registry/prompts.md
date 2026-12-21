# Prompts: MLflow 3, Part 2

Each prompt asks Gemini in Colab for one code cell. They work the same in any AI assistant (ChatGPT, Claude, ...). Read every line before you run it.

## Chapter 1: autologging
**P1.** Write one code cell. Load the iris dataset with scikit-learn, split it into train and test sets (test_size=0.25, stratify=y, random_state=42), and scale the features with StandardScaler fitted on the training set. Keep X_train_s, X_test_s, y_train, y_test. Print the MLflow version. Short, no comments.

**P2.** Write one code cell. Set the MLflow experiment "iris-autolog" and turn on mlflow.sklearn.autolog(). In a run named "knn-k3", train a KNeighborsClassifier with n_neighbors=3 on X_train_s, y_train. Autolog does not know about the test set, so compute the accuracy on X_test_s and log it with mlflow.log_metric("test_accuracy", ...). Keep the run in a variable called run and print the test accuracy. Short, no comments.

**P3.** Write one code cell. Use mlflow.MlflowClient() to get the run from run.info.run_id. Print how many params were logged and the first eight, the sorted metric names, the run's artifact paths, and the logged models of this experiment from mlflow.search_logged_models(output_format="list"). Short, no comments.

**P4.** Write one code cell. With autolog still on, train three more models in their own runs: "knn-k7" (KNeighborsClassifier n_neighbors=7), "logreg" (LogisticRegression max_iter=200) and "random-forest" (RandomForestClassifier n_estimators=100, random_state=42). For each, log test_accuracy on X_test_s and print the name and accuracy rounded to 3 decimals. Short, no comments.

**P5.** Write one code cell. In a run named "knn-grid", run GridSearchCV on KNeighborsClassifier with n_neighbors [1, 3, 5, 7, 9] and weights ["uniform", "distance"], cv=5, on X_train_s, y_train. Print best_params_ and best_score_. Then use mlflow.search_runs to count the child runs whose tag mlflow.parentRunId is this run's id. Short, no comments.

**P6.** Write one code cell. Start an MLflow 3 tracking server in the background with subprocess.Popen on port 5000. Colab shows it through a proxy inside an iframe, so pass --allowed-hosts "*", --cors-allowed-origins "*" and --x-frame-options NONE. Wait 20 seconds, then show it in this notebook with google.colab.output.serve_kernel_port_as_iframe(5000, height=800). Short, no comments.

**P7 (try it yourself).** Write one code cell. With autolog on, train a DecisionTreeClassifier(random_state=42) in a run named "decision-tree", log test_accuracy on X_test_s and print it.

## Chapter 2: search runs and the model registry
Note: prompt Q5 made Gemini pass `experiment_names` to `search_logged_models`, which raises a TypeError. The notebook has the fixed cell (`experiment_ids` and dictionary `order_by`).

**Q1.** Write one code cell. Use mlflow.search_runs to get every run of the experiment "iris-autolog" as a pandas DataFrame. Print its shape, then show the columns tags.mlflow.runName, metrics.test_accuracy and params.n_neighbors. Short, no comments.

**Q2.** Write one code cell. Search the "iris-autolog" runs again, but only top-level runs (filter_string "tags.mlflow.parentRunId IS NULL"), sorted by metrics.test_accuracy descending. Show run name and test accuracy. Short, no comments.

**Q3.** Write one code cell. Search "iris-autolog" for runs with metrics.test_accuracy > 0.92 whose run name starts with "knn" (attributes.run_name LIKE 'knn%'), sorted by test accuracy descending, max_results=3. Show run_id, run name and test accuracy. Keep the first row as best. Short, no comments.

**Q4.** Write one code cell. Find the logged model of the best run with mlflow.search_logged_models(filter_string=f"source_run_id = '{best.run_id}'", output_format="list"), load it with mlflow.pyfunc.load_model using models:/ and its model_id, predict X_test_s and print the accuracy against y_test. Short, no comments.

**Q5.** Write one code cell. Use mlflow.search_logged_models for the experiment, ordered by metrics.test_accuracy descending, output_format="list", and print each model's name, model_id and test_accuracy. Short, no comments.

**Q6.** Write one code cell. Register the best run's logged model as "iris-classifier" with mlflow.register_model, set the alias "champion" on that version with MlflowClient().set_registered_model_alias, then load models:/iris-classifier@champion and predict the first three rows of X_test_s. Print the version and the predictions. Short, no comments.

**Try it yourself:** find the runs with test_accuracy >= 0.92 that are not KNN, register the best as version 2 of iris-classifier, and move the champion alias to it.
