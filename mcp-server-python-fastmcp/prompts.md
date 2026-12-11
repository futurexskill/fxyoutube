# Prompts used in this video (paste into ChatGPT or any AI assistant)

## Notebook 1: first MCP server + client (mcp-1-first-mcp-server.ipynb)
1. Server
Write a Colab cell that starts with %%writefile store_server.py and creates a FastMCP server named "store" with
fastmcp. Add a dict ORDERS with two orders: "A100" shipped, eta "Thursday", and "A101" processing, eta "next week".
Add a dict POLICIES with "refunds" (within 30 days with a receipt, back to the original payment method in 5
business days) and "shipping" (3 to 5 business days, $4.99, free over $50). Add two tools using the mcp.tool decorator, with clear
docstrings: get_order_status(order_id: str) -> dict that returns the order or an error dict, and
get_policy(topic: str) -> str that looks up the lowercase topic or says no policy was found. End with
if __name__ == "__main__": mcp.run().

2. List tools
Write a Colab cell that connects to store_server.py with fastmcp's Client (async with, top-level await works in
Colab) and prints each tool's name, description and inputSchema.

3. Call tools
Write a Colab cell that connects with Client("store_server.py") and calls get_order_status with order_id "A100" and
get_policy with topic "Refunds", printing result.data for each.

4. Fix for notebooks (paste the failing cell into the prompt)
This Colab cell fails with "RuntimeError: Client failed to connect: fileno": (paste the cell from prompt 2 here)
My FastMCP server object is called mcp, in store_server.py. Fix the cell so it works in a notebook: import mcp from
store_server and connect in memory with Client(mcp), then list the tools the same way.

## Notebook 2: AI agent with human approval (mcp-2-agent-with-approval.ipynb)
1. Server
Write a Colab cell that starts with %%writefile store_server.py and creates a FastMCP server named "store". Add a
dict ORDERS: "A100" shipped, eta "Thursday", and "A101" processing, eta "next week". Add two tools using the
mcp.tool decorator, with clear docstrings: get_order_status(order_id: str) -> dict that returns the order or an
error dict, and cancel_order(order_id: str) -> dict that returns an error if the order doesn't exist or has
already shipped, and otherwise sets its status to "cancelled" and returns it. Say in its docstring that it changes
data.

2. Setup
Write a Colab cell that imports json, OpenAI, fastmcp's Client, and mcp from store_server, reads my API key from
Colab Secrets with userdata.get("OPENAI_API_KEY"), creates an OpenAI client, and sets MODEL = "gpt-5.4-mini" and
WRITE_TOOLS = {"cancel_order"}. No functions, no error handling.

3. Agent
Write an async function ask_agent(question) for Colab. Connect to the server in memory with Client(mcp), list its
tools and turn each into an OpenAI Responses API function tool (type, name, description, parameters from
input_schema). Then loop: call client.responses.create with MODEL, the messages and the tools, and instructions
"You are a store support agent. Use the tools to answer." If there are no function calls, return output_text.
Otherwise add response.output to the messages, and for each call print the tool name and arguments; if the tool is
in WRITE_TOOLS, ask the user with input() to approve with y, and if they don't, use an error result saying the user
did not approve; otherwise call the tool with the MCP client. Print the result and add a function_call_output with
the call_id and the result as JSON.
