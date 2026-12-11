"""Step 1: a Flask hello world. POST {"model": "knn"} to /model and get a sentence back."""
from flask import Flask, request

app = Flask(__name__)


@app.route('/model', methods=['POST'])
def hello_world():
    request_data = request.get_json(force=True)
    model_name = request_data['model']
    return "You are requesting for a {0} model".format(model_name)


if __name__ == '__main__':
    app.run(port=8000, debug=True)   # debug=True is for development only, never in production
