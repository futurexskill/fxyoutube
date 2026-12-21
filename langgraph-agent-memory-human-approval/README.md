# LangGraph: build an AI agent with memory and human approval

Resources for the FutureX Skills video **"LangGraph Hands-On Lab: Build an AI Agent with Memory and Human Approval"**.

| File | What it is |
|---|---|
| [`1-first-langgraph-agent.ipynb`](1-first-langgraph-agent.ipynb) | A store support agent: one tool (`get_order`), `StateGraph`, `ToolNode`, `tools_condition` |
| [`2-langgraph-memory.ipynb`](2-langgraph-memory.ipynb) | Memory with `InMemorySaver` and one `thread_id` per customer |
| [`3-human-in-the-loop.ipynb`](3-human-in-the-loop.ipynb) | A refund tool that pauses with `interrupt()` and continues with `Command(resume=...)` |
| [`prompts.md`](prompts.md) | The prompts used to generate the code |

Each notebook is complete on its own (2 and 3 include the earlier setup cells).

**Open in Colab:**
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/langgraph-agent-memory-human-approval/1-first-langgraph-agent.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/langgraph-agent-memory-human-approval/2-langgraph-memory.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/langgraph-agent-memory-human-approval/3-human-in-the-loop.ipynb

## How to run
1. Open a notebook in Google Colab (links above).
2. Open **Secrets** (the key icon on the left), add `OPENAI_API_KEY` with your OpenAI API key, and switch on notebook access. Never paste a key into a cell.
3. Run the cells top to bottom.

Orders and refunds are simulated.
