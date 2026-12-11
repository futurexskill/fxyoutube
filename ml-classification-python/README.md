# Build a Machine Learning Classification Model in Python (Beginner Tutorial)

Will a store customer buy? A K-nearest-neighbors classifier learns it from 40 customers' age and salary.

| File | What it is |
|---|---|
| `ml_pipeline.py` | the whole pipeline: load → split 80/20 → scale → train KNN (k = 5) → evaluate → predict → save |
| `storepurchasedata.csv` | the data: 40 customers, `Age`, `Salary`, `Purchased` |
| `prompt.md` | a 5-part prompt that makes an AI assistant write the same script, plus a review checklist |

```bash
pip install numpy pandas scikit-learn
python ml_pipeline.py
```

Expected: confusion matrix `[[3 0] [1 4]]`, accuracy `0.875`; age 40 / salary 20,000 → no (P = 0.2);
age 42 / salary 50,000 → yes (P = 0.8); `classifier.pickle` and `sc.pickle` written.

Key points
- Hold back test data the model never sees (here 8 of 40 customers).
- KNN measures distance, so scale the features: fit the scaler on the training data only.
- Accuracy = correct / all predictions = (4 + 3) / 8. With 8 test rows, treat it as a rough estimate.
- New data must be scaled with the same fitted scaler: save the model and the scaler together.
- Only load pickle files you trust; keep library versions the same when you load them.
