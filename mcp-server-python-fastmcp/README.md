# Build an MCP server in Python with FastMCP, and connect an AI agent

Resources for the FutureX Skills video **"Build an MCP Server in Python (FastMCP) and Connect an AI Agent"**.

| File | What it is |
|---|---|
| [`mcp-1-first-mcp-server.ipynb`](mcp-1-first-mcp-server.ipynb) | A FastMCP server with two tools, a client that lists and calls them, and the in-memory fix for notebooks |
| [`mcp-2-agent-with-approval.ipynb`](mcp-2-agent-with-approval.ipynb) | An AI agent (OpenAI Responses API) over the MCP server, with human approval before tools that change data |
| [`prompts.md`](prompts.md) | The prompts used to generate each cell with an AI assistant |

**Open in Colab:**
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/mcp-server-python-fastmcp/mcp-1-first-mcp-server.ipynb
- https://colab.research.google.com/github/futurexskill/fxyoutube/blob/main/mcp-server-python-fastmcp/mcp-2-agent-with-approval.ipynb

## How to run
1. Open a notebook in Google Colab (links above) and run the cells top to bottom. The first one installs `fastmcp`.
2. Notebook 2 calls the OpenAI API: open **Secrets** (the key icon), add `OPENAI_API_KEY`, and switch on notebook access. Never paste a key into a cell.
3. In a notebook the client connects to the server in memory with `Client(mcp)`. In a real app, run `store_server.py` as its own process (or on the web); the client code stays the same.
