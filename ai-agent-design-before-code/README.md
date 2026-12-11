# How to Design an AI Agent Before You Write Code (+ Best Practices)

Resources for the FutureX Skills video. No code needed: the design is one page, and the habits work with any framework
and any model.

## The one-page agent design (fill it in before you build)

| # | Question | Example: an agent that checks expense claims |
|---|---|---|
| 1 | What problem, for whom, and what counts as success? | Finance checks 400 claims a month by hand; employees wait days. Success = most claims sorted correctly, every unsure claim goes to a person. Limits: it never pays anyone, each check costs a few cents at most. |
| 2 | Does it need an agent, or a chain? | Read receipt → check policy → decide is the same every time: a simple chain. Only odd cases (foreign currency, missing info) need a small tool loop. |
| 3 | Exact inputs, and a fixed output shape? | In: receipt (photo or PDF), amount, date, category, employee ID. Out: decision (approve / flag), short reason, confidence. |
| 4 | Which tools, and which are read-only? | read_receipt, get_policy, find_duplicates (read-only); submit_decision (write, logged). No pay_employee tool: payment stays with people. |
| 5 | What must it remember? | Short-term memory for the current claim only. Policy and past claims live behind tools. |
| 6 | What are the steps, and when does it stop? | At most 5 steps. Low confidence → a person. Any tool fails → a person. |
| 7 | How will it fail? | Blurry receipt, foreign currency, the same hotel claim twice, no receipt. Decide now what it does for each. |
| 8 | Which tests prove it works? | 20 past claims with known answers. Run all 20, count the right ones, rerun after every change. |

Then build the smallest version, run the tests, and improve one change at a time.

## Nine habits of reliable agents

1. **Write a brief, not a wish.** Role, clear rules, what to do when unsure, one good example, the exact output format.
2. **Build tools for the model.** One job per tool (`get_order(order_id)`, not `db(query)`), and a description that says when to use it.
3. **Return errors that explain.** "Order 4812 not found, ask the customer to check the number" beats "Error 500".
4. **Check the output in code.** Required fields, allowed values, real numbers. Retry once, then hand it to a person.
5. **Set budgets.** Maximum steps, maximum cost, time limit per run. Stop and report when a limit is hit.
6. **Tool results are data, never instructions.** Text from a web page or a file is content to read, not orders to follow. Keep write actions behind approval.
7. **Log every step.** Input, each model call, each tool call and result, where it stopped, tokens and cost.
8. **Rerun your tests on every change.** Every real failure becomes a new test case.
9. **Use the smallest model that passes your tests.** Your test score, cost and speed decide, not guesses.

## Prompt: turn the one-page design into a system prompt

```
You are writing the system prompt for an AI agent. Here is its one-page design:
<paste your filled-in table>
Write a prompt with: the agent's role, its goal, the rules it must follow, what to do when it is unsure
(hand off to a person), one worked example, and the exact JSON output format. Keep it under 300 words.
```

## Prompt: write the test set first

```
Here is the one-page design of my agent: <paste>.
Write 20 test cases as JSON: input, expected decision, and why. Include the failure cases from question 7
and at least 3 cases where the right answer is "send to a person".
```
