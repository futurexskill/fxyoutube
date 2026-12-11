# Prompts used in this video (paste into ChatGPT or any AI assistant)

1. Setup
Write a Colab cell that imports json and OpenAI, reads my API key from Colab Secrets with userdata.get("OPENAI_API_KEY"), creates a client, and sets MODEL = "gpt-5.4-mini" and JUDGE_MODEL = "gpt-5.4". Then store this store handbook in a string called handbook, exactly as written:
Refunds: Customers can request a refund within 30 days of purchase with a receipt. Refunds go back to the original payment method within 5 business days.
Shipping: Standard shipping takes 3 to 5 business days and costs $4.99. Orders over $50 ship free.
Express shipping: Orders placed before 2 pm arrive the next business day. Express shipping costs $14.99.
Returns: Items can be returned in store or by mail. Sale items can be exchanged but not refunded.
Damaged items: Customers must send a photo of the damaged item within 7 days of delivery to get a replacement.
Support: Customer support is available through chat and email, Monday to Friday, 9 am to 6 pm.

2. Two prompt versions
Write a Colab cell with two system prompts. PROMPT_V1: "You are a store support assistant. Answer only from the handbook below. If the answer is not in the handbook, say \"I don't know.\"" PROMPT_V2: "You are a store support assistant. Answer only from the handbook below. You may draw simple conclusions from it: for example, if it lists the days support is open, any other day is closed. If the handbook does not cover the question at all, say \"I don't know.\"" Add a function ask(prompt, question) that calls client.responses.create with MODEL, instructions set to the prompt plus two newlines plus the handbook, and the question as input, and returns output_text.

3. Test cases
Write a Python list called cases with 10 dicts, each with "question" and "reference" (the correct answer): refund time -> within 30 days with a receipt; standard shipping price -> $4.99; a $60 order, do I pay shipping -> no, orders over $50 ship free; express ordered at 1 pm -> next business day; refund on a sale item -> no, sale items can be exchanged but not refunded; my mug arrived broken -> send a photo within 7 days of delivery; is support open on Saturday -> no, Monday to Friday 9 am to 6 pm; express shipping price -> $14.99; do you sell gift cards -> I don't know, not in the handbook; what is your phone number -> I don't know, not in the handbook.

4. Judge
Write a function judge(question, reference, answer) that asks JUDGE_MODEL with client.responses.create whether the assistant's answer agrees with the reference answer, and asks for JSON only: {"pass": true or false, "reason": "one short sentence"}. Parse it with json.loads and return the dict.

5. Compare versions
Write a Colab cell that, for PROMPT_V1 and then PROMPT_V2, runs every case through ask(), judges it, prints each failure with the question, the answer and the judge's reason, and then prints the version name and its score out of 10.
