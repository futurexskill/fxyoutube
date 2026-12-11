"""Step 3: the model as a Cloud Run function (formerly Cloud Functions), HTTP trigger, entry point hello_world.
Upload classifier.pickle and sc.pickle to a Cloud Storage bucket first (folder models/), then set BUCKET below.
The model is downloaded and unpickled once per instance, at module level, so warm requests only predict."""
import pickle

import numpy as np
from google.cloud import storage

BUCKET = 'YOUR_BUCKET_NAME'

bucket = storage.Client().get_bucket(BUCKET)
bucket.blob('models/classifier.pickle').download_to_filename('/tmp/classifier.pickle')   # /tmp is the only
bucket.blob('models/sc.pickle').download_to_filename('/tmp/sc.pickle')                   # writable folder
serverless_classifier = pickle.load(open('/tmp/classifier.pickle', 'rb'))
serverless_scaler = pickle.load(open('/tmp/sc.pickle', 'rb'))


def hello_world(request):
    request_json = request.get_json()      # the request arrives as a Flask request
    age = request_json['age']
    salary = request_json['salary']
    pred_proba = serverless_classifier.predict_proba(serverless_scaler.transform(np.array([[age, salary]])))[:, 1]
    print(pred_proba)
    print(age)
    print(salary)
    return "The prediction is {}".format(pred_proba)
