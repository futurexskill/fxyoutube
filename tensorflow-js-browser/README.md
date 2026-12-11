# Run a machine learning model in the browser with TensorFlow.js

Code for the FutureX Skills video **"TensorFlow.js Explained: Run a Machine Learning Model in the Browser"**.
Train a small model in Python with scikit-learn, export what it learned to a JSON file, and make the prediction in
the web page with TensorFlow.js: no server, no API, the data never leaves the user's device.

| File | What it is |
|---|---|
| `storepurchasedata.csv` | the 40-row dataset (Age, Salary, Purchased) |
| `export_model.py` | trains KNN (k=5) + a StandardScaler and writes `model.json` (scaler + training points) |
| `knn.js` | the prediction in TensorFlow.js: scale, distances, k nearest, average label |
| `index.html` | the page: loads TensorFlow.js and `model.json`, predicts on click |
| `model.json` | the exported model (re-created by `export_model.py`) |

## Run it
```bash
pip install pandas scikit-learn
python export_model.py          # prints Python's answers and writes model.json
python -m http.server 8000      # pages can't fetch model.json from file://, so serve the folder
```
Open http://localhost:8000, enter age 40 and salary 20000 (probability 0.2), then 42 and 50000 (0.8): the same
answers Python gives. The page works as static hosting too (GitHub Pages, any bucket), with no backend.

Remember the trade-offs from the video: the model downloads with the page, it runs at the speed of the user's
device, and anyone can copy it, so never ship a private model this way.
