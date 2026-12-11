"""Step 2: the model behind the API. Run train_model.py once first (it writes classifier.pickle and sc.pickle).
POST {"age": 40, "salary": 20000} to /model -> the probability of buying."""
import pickle

import numpy as np
from flask import Flask, request

local_classifier = pickle.load(open('classifier.pickle', 'rb'))
local_scaler = pickle.load(open('sc.pickle', 'rb'))

app = Flask(__name__)


@app.route('/model', methods=['POST'])
def hello_world():
    request_data = request.get_json(force=True)
    age = request_data['age']
    salary = request_data['salary']
    print(age)
    print(salary)
    # the model was trained on scaled values, so every request is scaled the same way
    pred_proba = local_classifier.predict_proba(local_scaler.transform(np.array([[age, salary]])))[:, 1]
    return "The prediction is {}".format(pred_proba)


if __name__ == '__main__':
    app.run(port=8005, debug=True)   # each port belongs to one program: pick a free one
