# Function calling and the agent loop, from scratch (Python, no framework)

Notebook and prompts for the FutureX Skills hands-on lab video. Tested in Google Colab in December 2026 with the
OpenAI Responses API and model `gpt-5.4-mini`. Free to use.

## What you build
A small store assistant: two Python functions (`get_order_status`, `check_stock`), tool descriptions the model can
read, one round of function calling by hand, then an agent loop that keeps calling tools until it can answer.

## Run it
1. Open `function-calling-agent-loop.ipynb` in Google Colab (File → Upload notebook).
2. Click the key icon on the left (Secrets), add `OPENAI_API_KEY` with your own key and turn **Notebook access** on.
   Never paste a key into a cell or a screenshot.
3. Run the cells top to bottom. The last three cells ask three questions: one needs two tools, one needs one tool,
   one needs none.

## Files
- `function-calling-agent-loop.ipynb`: the cells from the video
- `prompts.md`: the prompts used to generate each cell with an AI assistant

## Try it yourself
Add a third tool, like a refund check, and ask a question that needs all three tools.
