"""Step 2 client: start classifier_rest_service.py first, then run this."""
import json

import requests

url = 'http://127.0.0.1:8005/model'
request_data = json.dumps({'age': 40, 'salary': 20000})
response = requests.post(url, request_data)
print(response.text)          # The prediction is [0.2]; try age 42, salary 50000 -> [0.8]
