# Prompts used in this video (paste into ChatGPT or any AI assistant)

## Notebook 1: embeddings and semantic search (rag-1-embeddings-search.ipynb)
1. Setup
Write a Colab cell that imports OpenAI and numpy, reads my API key from Colab Secrets with
userdata.get("OPENAI_API_KEY"), creates an OpenAI client, and sets EMBED_MODEL = "text-embedding-3-small".
No functions, no error handling.

2. Documents
Give me a Python list called docs with 8 short, one-sentence store policies about refunds, shipping, returns,
gift cards, support hours, damaged items and member shipping.

3. Embeddings
Write a function embed(texts) that sends a list of texts to the OpenAI embeddings API with EMBED_MODEL and returns
a numpy array with one row per text. Then embed docs into doc_vectors and print its shape.

4. Similarity
Write a function cosine(a, b) that returns the cosine similarity of two numpy vectors in one line.

5. Search
Write a function search(question, k=3) that embeds the question, scores it against every row of doc_vectors with
cosine, and prints the top k scores (2 decimals) with their documents. Then call it with "Can I get my money back?".

## Notebook 2: RAG Q&A with citations (rag-2-qa-over-documents.ipynb)
1. Setup
Write a Colab cell that imports OpenAI and numpy, reads my API key from Colab Secrets with
userdata.get("OPENAI_API_KEY"), creates an OpenAI client, and sets EMBED_MODEL = "text-embedding-3-small" and
CHAT_MODEL = "gpt-5.4-mini". No functions, no error handling.

2. Handbook
Write a short store handbook as a Python triple-quoted string called handbook, with 6 paragraphs separated by blank
lines. Start each paragraph with its topic and a colon: Refunds (within 30 days with a receipt, money back to the
original payment method within 5 business days), Shipping (3 to 5 business days, $4.99, free over $50), Express
shipping (ordered before 2 pm arrives next business day, $14.99), Returns (in store or by mail, sale items can be
exchanged but not refunded), Damaged items (send a photo within 7 days, free replacement), Support (chat and email,
Monday to Friday, 9 am to 6 pm Eastern).

3. Chunks
Split handbook into a list called chunks on blank lines, strip each chunk, then print how many chunks there are and
the first chunk.

4. Retrieve
Write embed(texts) that returns a numpy array of OpenAI embeddings with EMBED_MODEL, one row per text, and embed
chunks into chunk_vectors. Then write retrieve(question, k=2) that returns the k chunks with the highest cosine
similarity to the question, using numpy. Print retrieve("How long does a refund take?").

5. Answer
Write answer(question) that calls retrieve, numbers the sources like [1] and [2], and calls
client.responses.create with CHAT_MODEL. The instructions: answer only from the sources, cite the source number,
and if the answer is not in the sources, say: I don't know. Return response.output_text. Then print
answer("How long does a refund take?").

## Notebook 3: Chroma vector database (rag-3-vector-database-chroma.ipynb)
1. Setup
Write a Colab cell that imports chromadb and embedding_functions from chromadb.utils, reads my API key from Colab
Secrets with userdata.get("OPENAI_API_KEY"), and creates embed_fn = embedding_functions.OpenAIEmbeddingFunction
with that key and model_name "text-embedding-3-small". No functions, no error handling.

2. Collection
Create a chromadb PersistentClient that saves to the folder "chroma_db", then get or create a collection called
"handbook" that uses embed_fn. Add the chunks list to it with ids "chunk-0", "chunk-1" and so on, and metadata
{"topic": ...} where the topic is the text before the first colon of each chunk. Print the collection count.

3. Query
Query the collection with "How long does a refund take?" and n_results=2, then print each distance rounded to 2
decimals next to its document.

4. Reload
Create a second PersistentClient on the same "chroma_db" folder, get the "handbook" collection with embed_fn, and
print its count, to show the data was saved to disk.

5. Filter
Query the collection with "How much does shipping cost?" and n_results=1 twice: once with no filter, and once with
where={"topic": "Express shipping"}. Print the document each time.
