# LangGraph multi-agent: a supervisor and two specialists

Resources for the FutureX Skills video **"Multi-Agent AI with LangGraph: Supervisor + Specialists | Hands-On Lab"**.

| File | What it is |
|---|---|
| [`langgraph-multi-agent.ipynb`](langgraph-multi-agent.ipynb) | An orders agent, a policy agent, and a supervisor that routes with structured output (`with_structured_output(Route)`) and loops until every part of the question is answered |
| [`prompts.md`](prompts.md) | The prompts used to generate the code |

**Open in Colab:** https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/langgraph-multi-agent/langgraph-multi-agent.ipynb

## How to run
1. Open the notebook in Google Colab (link above).
2. Open **Secrets** (the key icon on the left), add `OPENAI_API_KEY` with your OpenAI API key, and switch on notebook access. Never paste a key into a cell.
3. Run the cells top to bottom.

## The bug from the video
The first version of the tool was `search_policies(topic: str)`. The model invented topics such as "returns policy timeframe", so the lookup found nothing. The notebook has the fixed version: `topic: Literal["returns", "shipping", "hours"]`. To see the bug, change it back to `str` and run all cells again.

## Try it yourself
1. Add a third specialist, **shipping**, with its own tool (one more word in `Route`, one more node, one more edge).
2. Add a **refund** specialist whose tool calls `interrupt()` and waits for a human.
3. Ask about the weather: which specialist gets the question, and what does it say?

Orders and policies are made-up examples. Model answers can differ from the video.
