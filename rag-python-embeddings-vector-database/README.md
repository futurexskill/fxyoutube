# RAG in Python: embeddings, a RAG Q&A app and a Chroma vector database

Resources for the FutureX Skills video **"RAG Tutorial in Python: Embeddings, Vector Database and Q&A in Colab"**.

| File | What it is |
|---|---|
| [`rag-1-embeddings-search.ipynb`](rag-1-embeddings-search.ipynb) | Embeddings with `text-embedding-3-small`, cosine similarity, semantic vs keyword search |
| [`rag-2-qa-over-documents.ipynb`](rag-2-qa-over-documents.ipynb) | Chunking, retrieval and answers only from the sources, with citations and "I don't know" |
| [`rag-3-vector-database-chroma.ipynb`](rag-3-vector-database-chroma.ipynb) | Chroma `PersistentClient`: store, query, reload from disk, add documents, metadata filters |
| [`prompts.md`](prompts.md) | The prompts used to generate each cell with an AI assistant |

**Open in Colab:**
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/rag-python-embeddings-vector-database/rag-1-embeddings-search.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/rag-python-embeddings-vector-database/rag-2-qa-over-documents.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/rag-python-embeddings-vector-database/rag-3-vector-database-chroma.ipynb

## How to run
1. Open a notebook in Google Colab (links above).
2. Open **Secrets** (the key icon on the left), add `OPENAI_API_KEY` with your OpenAI API key, and switch on notebook access. The code reads it with `userdata.get("OPENAI_API_KEY")`; never paste a key into a cell.
3. Run the cells top to bottom. Outside Colab, set the `OPENAI_API_KEY` environment variable and replace `userdata.get(...)` with `os.environ["OPENAI_API_KEY"]`.
