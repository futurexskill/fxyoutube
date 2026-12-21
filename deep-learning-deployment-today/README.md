# Deploying a deep learning model today: notes and cheat sheet

Notes for the FutureX Skills video. Written in December 2026: tools change, so check the current documentation before you start a project.

## The four steps

| Step | Still holds | Common choice today |
|---|---|---|
| Save | PyTorch state dict, SavedModel | weights-only loading, `.keras` files |
| Convert | export to ONNX | run it directly with ONNX Runtime |
| Serve | Flask, TensorFlow Serving | FastAPI, vLLM for language models |
| Run | Docker | serverless containers, a current Python version |

Only open pickle files you trust: loading one can run code.

## How to serve it: four questions

1. How fast must it answer?
2. How many requests, and are they steady?
3. What does it cost when nobody uses it?
4. Who keeps it running?

| Option | Good for | Watch out for |
|---|---|---|
| Your own REST API | full control, easy start | you run and scale it |
| Model server | high, steady traffic on a GPU (batching) | data preparation lives elsewhere |
| Serverless | traffic that comes and goes, scales to zero | cold starts, longer for big models |
| Browser | private data, quick reactions | download size, the user's device, the model can be copied |

## No server at all

| Technique | Use it for | Look further when |
|---|---|---|
| Formula | simple, linear models | the model is non-linear |
| Code | small models inside an app | it's big: use ONNX |
| Database | a small team, small models | many models: use a registry |
| Browser | privacy, quick reactions | the model is large or secret |

A linear model in one line of SQL:

```sql
SELECT 610710 - 72635 * distance AS price FROM houses
```

## From counting words to meaning

| Method | What it does |
|---|---|
| Bag of words | counts the words |
| tf-idf | rare words count more |
| Word embeddings | similar words sit close together |
| Transformers | the sentence decides the meaning |

`similarity.py` compares "Great food", "A delicious meal" and "Great parking" with word counts, tf-idf and sentence embeddings.
Your tf-idf number for food/parking is 0.37, not the 0.12 in the video: the video uses the textbook formula, and scikit-learn smooths it.
The ranking is the same in both.

## Try it

- Take one model you have built and answer the four questions. Which option do they point to?
- Could that model run without a server?
- Write three sentences: two that mean the same with no shared word, and one that shares a word but means something else. Which method gets it right?
