# Deploy a machine learning model as a REST API (Flask + Cloud Run functions)

Code for the FutureX Skills video **"Deploy a Machine Learning Model as a REST API (Flask + Cloud Run)"**.
A small scikit-learn classifier (KNN on age + salary: does a customer buy?) goes behind a Flask REST API on your
computer, then into Google Cloud as a serverless Cloud Run function.

| File | What it is |
|---|---|
| `storepurchasedata.csv` | the 40-row dataset (Age, Salary, Purchased) |
| `train_model.py` | trains the model and saves `classifier.pickle` + `sc.pickle` (the scaler) |
| `flask_hello_world.py` + `rest_client.py` | step 1: a Flask server on port 8000 and a client that POSTs JSON |
| `classifier_rest_service.py` + `ml_rest_client.py` | step 2: the model behind the API on port 8005 |
| `cloud-run-function/` | step 3: `main.py` + `requirements.txt` for a Cloud Run function (HTTP trigger, entry point `hello_world`) |

## Run it locally
```bash
pip install -r requirements.txt
python train_model.py                  # writes classifier.pickle and sc.pickle
python classifier_rest_service.py      # leave it running
python ml_rest_client.py               # The prediction is [0.2]
```
Or with curl (step 4 of the video uses Postman with the same request):
```bash
curl -X POST http://127.0.0.1:8005/model -H "Content-Type: application/json" -d '{"age": 42, "salary": 50000}'
```

## Deploy as a Cloud Run function
1. Create a Cloud Storage bucket and upload `classifier.pickle` and `sc.pickle` into a `models/` folder.
2. Create a Cloud Run function: HTTP trigger, a current Python 3 runtime, entry point `hello_world`.
3. Paste `cloud-run-function/main.py` and `requirements.txt`, set `BUCKET`, and pin scikit-learn to the version that
   saved your pickles. Deploy.
4. Test it with `{"age": 40, "salary": 20000}` (0.2) and `{"age": 42, "salary": 50000}` (0.8).
   Allow unauthenticated calls only for a demo; require authentication in production.
