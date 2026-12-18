# Databricks AI Engineering: MLflow experiment tracking and the model registry (Free Edition)

Notebook for the FutureX Skills hands-on video. Free to use. Tested in December 2026.

In the video, the Databricks Assistant (the AI assistant built into notebooks) writes the code from short requests, so
the code on screen can differ a little from run to run. This notebook does the same steps, in the same order. The
model cells were run with MLflow and scikit-learn; the last cell (register in code) uses Unity Catalog, the same calls
as the Part 2 labs.

## Before you start
- A Databricks Free Edition workspace: search "Databricks Free Edition", sign up, choose a personal account.
  Notebooks run on serverless compute; there's nothing to start.
- The data: 1,554 customers with Age, Salary and Purchased (0/1), read from a public GitHub CSV.

## Steps
**1. Tour and notebook**
1. Workspace → your home folder → Create → Folder `AI-Engineering`.
2. In that folder: Create → Notebook. Name it `FX Customer Purchase Model`.
3. Import `customer-purchase-mlflow.ipynb` instead if you prefer: ⋮ → Import → File.
   (Also worth a look in the sidebar: Compute, Catalog, Experiments, Models, Serving.)

**2. Train a first model (cell 1)**: k-nearest neighbors on Age and Salary; prints the test accuracy.
In the video the request to the Assistant is: a simple k-nearest-neighbors classification example on the customer
purchase dataset, read directly from its GitHub URL.

**3. Predict (cell 2)**: one new customer → "will purchase" or "will not purchase".

**4. Track with MLflow (cell 3)**: `mlflow.sklearn.autolog()` + a run. Open **Experiments** → `FX Customer Purchase
Model` → the run: parameters, metrics, artifacts (the model) and a link back to the notebook. Run the cell again and
compare the two runs (select both → Compare).

**5. Another model (cell 4)**: logistic regression as a new run. Compare it with the KNN runs.

**6. Register the best model**
1. Open the best run → **Register model** → name `workspace.default.CustomerPurchasePredictionModel` (catalog
   `workspace`, schema `default`) → Register.
2. **Models** (or Catalog → workspace → default) shows version 1.
3. Rerun a model, open the new run → Register model → pick the same model: version 2.
4. Or run cell 5, which registers the last run in code.

## Cost and clean-up
The Free Edition has no charges. To tidy up, delete the model under Catalog → workspace → default, and the experiment
under Experiments.

Next: Part 2 (Unity Catalog, model aliases, LLM tracing and LLM judges) is in `databricks-ai-engineering-part2/`.
