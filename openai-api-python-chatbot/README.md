# OpenAI API in Python: text, structured output, images and a chatbot with memory

Resources for the FutureX Skills video **"OpenAI API Python Tutorial: Build a Chatbot with Memory in Colab"**.

| File | What it is |
|---|---|
| [`openai-text-data-images.ipynb`](openai-text-data-images.ipynb) | `responses.create` with token usage, structured output with Pydantic and `responses.parse`, `images.generate` |
| [`chatbot-with-memory.ipynb`](chatbot-with-memory.ipynb) | A chat function that chains turns with `previous_response_id`, and what memory costs in input tokens |

**Open in Colab:**
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/openai-api-python-chatbot/openai-text-data-images.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/openai-api-python-chatbot/chatbot-with-memory.ipynb

## How to run
1. Open a notebook in Google Colab (links above). The `openai` library is preinstalled there.
2. Open **Secrets** (the key icon on the left), add `OPENAI_API_KEY` with your OpenAI API key, and switch on notebook access. Never paste a key into a cell.
3. Run the cells top to bottom. Elsewhere: `pip install openai pydantic`, set the `OPENAI_API_KEY` environment variable and use `os.environ["OPENAI_API_KEY"]` instead of `userdata.get(...)`.
