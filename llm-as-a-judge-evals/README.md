# LLM as a Judge: Build an Eval Set and Catch Regressions

Resources for the FutureX Skills video. Two Google Colab notebooks, plus the exact prompts used to generate every cell
with an AI assistant.

| File | What it is |
|---|---|
| `evals-1-eval-set.ipynb` | Lab 1: a store-support assistant, an eval set of 10 questions with expected phrases, a plain-code check. Result 9/10, and the one failure shows what to fix. |
| `evals-2-llm-judge-regression.ipynb` | Lab 2: an LLM judge (question + reference + answer → JSON pass/fail + reason) and a regression test of two prompt versions on the same 10 cases. Result: v1 8/10, v2 10/10. |
| `evals-1-prompts.md`, `evals-2-prompts.md` | The prompts for each cell. Paste them into ChatGPT or any AI assistant. |

## Run it
1. Open a notebook in Google Colab (File → Upload notebook).
2. Add your OpenAI API key in the Secrets panel (key icon) as `OPENAI_API_KEY`, and switch on notebook access.
3. Run the cells top to bottom. Each lab makes a few dozen small API calls (a few cents).

## Key points
- An **eval set** is a fixed list of questions with known good answers. Rerun it after every prompt or model change.
- Test what the app should **refuse** as well as what it should answer.
- **Plain-code checks** (expected phrases) are fast and free, but they break when the model says the right thing in other words.
- An **LLM judge** compares meaning: give it the question, a reference answer and the app's answer, and ask for JSON only (`pass`, `reason`).
- A **regression test** runs two versions on the same cases: you see what the change fixed and what it broke.
