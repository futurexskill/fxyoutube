# Prompts used in this video (paste into ChatGPT or any AI assistant)

1. Setup
Write a Colab cell that imports OpenAI, reads my API key from Colab Secrets with userdata.get("OPENAI_API_KEY"), creates a client, and sets MODEL = "gpt-5.4-mini". Then store this store handbook in a string called handbook, exactly as written:
Refunds: Customers can request a refund within 30 days of purchase with a receipt. Refunds go back to the original payment method within 5 business days.
Shipping: Standard shipping takes 3 to 5 business days and costs $4.99. Orders over $50 ship free.
Express shipping: Orders placed before 2 pm arrive the next business day. Express shipping costs $14.99.
Returns: Items can be returned in store or by mail. Sale items can be exchanged but not refunded.
Damaged items: Customers must send a photo of the damaged item within 7 days of delivery to get a replacement.
Support: Customer support is available through chat and email, Monday to Friday, 9 am to 6 pm.

2. Assistant
Write a function answer(question) that calls client.responses.create with MODEL, the question as input, and instructions: "You are a store support assistant. Answer only from the handbook below. If the answer is not in the handbook, say \"I don't know.\"" followed by two newlines and the handbook. Return output_text.

3. Eval set
Write a Python list called eval_set with 10 test cases. Each is a dict with "question" and "expected", a list of lowercase phrases the answer must contain:
refund time -> "30 days"; standard shipping price -> "$4.99"; a $60 order, do I pay shipping -> "free"; express ordered at 1 pm, when does it arrive -> "next business day"; refund on a sale item -> "exchange"; my mug arrived broken -> "photo" and "7 days"; is support open on Saturday -> "monday to friday"; express shipping price -> "$14.99"; do you sell gift cards -> "i don't know"; what is your phone number -> "i don't know".

4. Run the evals
Write a Colab cell that runs every case in eval_set through answer(), checks that every expected phrase appears in the lowercased answer (replace curly apostrophes with straight ones first), prints PASS or FAIL with the question and the answer, and prints how many passed out of the total.
