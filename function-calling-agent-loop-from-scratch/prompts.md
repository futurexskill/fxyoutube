# Prompts used in this lab (paste into ChatGPT or any AI assistant)

1. Store data and functions
Write a Google Colab cell for a small online store. Import json and OpenAI, read the key with google.colab userdata.get("OPENAI_API_KEY"), create the client, and set MODEL = "gpt-5.4-mini". Add a dict ORDERS: "A100" shipped, eta "Thursday", product "blue mug"; "A101" processing, eta "next week", product "travel bottle". Add a dict STOCK: "blue mug" 12, "red mug" 0, "travel bottle" 3. Add two plain Python functions: get_order_status(order_id) that returns the order or {"error": "Order not found"}, and check_stock(product) that returns {"product": ..., "in_stock": ...} or {"error": "Unknown product"}. Reply with only the code block.

2. Tool descriptions
Now write a cell with TOOLS, a list of two tool definitions for the OpenAI Responses API (type "function", name, description, parameters as JSON Schema with required fields and additionalProperties False), one for each function. Also add FUNCS = {"get_order_status": get_order_status, "check_stock": check_stock}. Reply with only the code block.

3. One round of function calling
Write a cell that does ONE round of function calling by hand, so a beginner can see each step. Ask "Where is my order A100?" with client.responses.create(model=MODEL, input=messages, tools=TOOLS). Print each item in response.output with its type, name and arguments. Then take the function_call, run the matching Python function from FUNCS with json.loads of its arguments, print the result, append response.output and a function_call_output item (call_id, output as a JSON string) to messages, call the model again and print response.output_text. Short comments. Reply with only the code block.

4. The agent loop
Now turn that into an agent loop: def run_agent(question, max_steps=5). Use instructions="You are a friendly store assistant. Answer in one or two short sentences.". In each step call the model; if there are no function_call items, return response.output_text. Otherwise run every call, print "step N: name(arguments) -> result", and append the outputs. After max_steps return "Stopped: too many steps.". Reply with only the code block.
