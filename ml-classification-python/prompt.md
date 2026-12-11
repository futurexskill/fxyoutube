# Prompt: let an AI assistant write the whole ML pipeline

Paste this into ChatGPT, Claude or Gemini, and attach `storepurchasedata.csv`:

> **Goal:** Build a classification model that predicts whether a store customer purchases.
> **Data:** `storepurchasedata.csv`, columns `Age`, `Salary`, `Purchased` (0 = no, 1 = yes), 40 rows.
> **Steps:** load the data → split it 80/20 into training and test sets → scale the features with StandardScaler
> (fit on the training data only) → train a K-nearest-neighbors classifier with k = 5 → evaluate it with a confusion
> matrix and the accuracy → predict for a customer aged 42 with a salary of 50,000 → save the trained model and the
> scaler to two pickle files.
> **Output:** one complete Python script, with a comment on every step.
> **Constraints:** use pandas and scikit-learn; `random_state = 0` for the split.

Then review the code before you trust it:
1. Run it yourself, end to end.
2. Check that the scaler is fit on the training data only, then applied to the test data.
3. Compare with the hand-built result: same split and KNN → 87.5% accuracy (7 of 8 test customers).
4. Ask the AI to explain any line you don't understand.
