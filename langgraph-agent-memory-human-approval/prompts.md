# Prompts used in the video (paste into ChatGPT or any AI assistant)

## Lab 1: Your first LangGraph agent

1. Model
Write a Colab cell that reads my OpenAI key from Colab Secrets with userdata.get("OPENAI_API_KEY") and creates llm = ChatOpenAI(model="gpt-5.4-mini") from langchain_openai. No functions, no error handling. Reply with only the code block.

2. Tool
Write a LangChain tool called get_order(order_id: str) with the @tool decorator and a one-line docstring. It looks the ID up in a dict ORDERS = {"A1001": "shipped, arriving Thursday", "A1002": "processing, ships tomorrow"} and returns "no order with that ID" if missing. Then make tools = [get_order] and llm_with_tools = llm.bind_tools(tools). Reply with only the code block.

3. Graph
Write a LangGraph StateGraph using MessagesState for a store support assistant. A SYSTEM prompt string: "You are the support assistant for an online store. Use the tools for order questions. If you don't know, say so." An "assistant" node calls llm_with_tools with the system prompt plus the messages. Add a ToolNode(tools) called "tools", an edge from START to assistant, tools_condition from assistant, an edge from tools back to assistant. Name the builder builder and compile it into graph. Reply with only the code block.

4. Picture of the graph
Show my LangGraph graph as a picture in Colab with draw_mermaid_png. Reply with only the code block.

## Lab 2: Memory

1. Checkpointer and thread ID
Recompile my LangGraph builder with an InMemorySaver checkpointer, and make a config with thread_id "customer-1". Reply with only the code block.

2. Helper
Write a helper ask(text, config) that invokes my LangGraph graph with one user message and prints only the last message content. Then ask "Hi, I'm Maya. Where is my order A1001?" Reply with only the code block.

## Lab 3: Human approval

1. Refund tool with interrupt
Write a LangChain tool refund_order(order_id: str, amount: float) that calls LangGraph interrupt() with the action, order_id and amount, and refunds only if the human answer is "approve", otherwise returns "Refund rejected by a human reviewer." Add to SYSTEM: " For refund requests, call refund_order right away." Then rebuild my graph exactly as before with tools = [get_order, refund_order] and an InMemorySaver checkpointer. Reply with only the code block.

2. Ask for a refund
Ask my LangGraph graph, on thread "refund-1": "Please refund $25 for order A1001, it arrived damaged." Then print only the interrupt value. Reply with only the code block.
