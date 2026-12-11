"""Step 1 client: start flask_hello_world.py first, then run this."""
import json

import requests

url = 'http://127.0.0.1:8000/model'
request_data = json.dumps({'model': 'knn'})
response = requests.post(url, request_data)
print(response.text)
