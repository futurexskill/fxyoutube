# Why AI forgets: the context-window test (prompts, code and results)

The prompts, test code and raw results behind the FutureX Skills video "Why AI Forgets: Context Windows Explained".
Tested with the OpenAI API in December 2026. Free to use.

## What the test does
A made-up library's daily log ("Day 12: the map room received 31 donated books.") of four lengths: about 1,600,
12,400, 49,000 and 92,000 words (2,299 to 133,262 tokens by the API's own count). Three models: gpt-4o-mini,
gpt-4.1-mini and gpt-5-mini. Three tasks, each answer graded by code, not by eye:
1. Find one fact: one safe code among 6 decoys, at 5 positions in the log.
2. Which code is current: the code is changed 5 times; the right answer is the last change.
3. Counting: how often the garden terrace closed early (the true count comes from the generated log).

## Files
- `prompts.md`: the exact system message, user message and questions.
- `find_one_fact.py`: the log generator, the over-the-limit request and task 1. Writes `results.json`.
- `track_changes_and_count.py`: tasks 2 and 3, three different logs per length. Writes `results2.json`.
- `results/`: the results from the video (`results.json`, `results2.json`) and their summary `facts.json`
  (every number in the video comes from it).

## Run it yourself
1. `pip install openai`
2. Set your key: `export OPENAI_API_KEY=...` (never put the key in the code).
3. `python find_one_fact.py`, then `python track_changes_and_count.py`.

The logs are generated with fixed seeds, so you get the same logs as in the video; model answers can vary a little.
The full run costs about $1 on the API. To spend less, shorten `MODELS` or `LENGTHS` at the top of `find_one_fact.py`
(the second script uses the same lists). Both scripts save progress in a `.partial.jsonl` file, so a rerun skips what
is already done.

## Try other models
Change `MODELS` to any chat model your account can use. Models with a bigger context window won't hit the 400 error
at 120k tokens, but watch tasks 2 and 3: fitting in the window isn't the same as keeping track of it.
