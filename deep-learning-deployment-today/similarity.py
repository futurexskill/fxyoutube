"""Compare three short reviews with word counts, tf-idf and sentence embeddings.
pip install scikit-learn openai      (set the OPENAI_API_KEY environment variable for the embeddings part)"""
import os

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

reviews = ["Great food", "A delicious meal", "Great parking"]


def show(name, vectors):
    s = cosine_similarity(vectors)
    print(f"{name:12} food/parking {s[0][2]:.2f}   food/meal {s[0][1]:.2f}")


show("word counts", CountVectorizer().fit_transform(reviews))
show("tf-idf", TfidfVectorizer().fit_transform(reviews))

if os.environ.get("OPENAI_API_KEY"):
    from openai import OpenAI
    data = OpenAI().embeddings.create(model="text-embedding-3-small", input=reviews).data
    show("embeddings", [d.embedding for d in data])
