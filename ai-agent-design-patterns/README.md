# AI Agent Design Patterns Explained (with Architecture)

Resources for the FutureX Skills video. No code needed: the architecture and the seven patterns work with any framework
and any model.

## The parts of every agent

| Part | What it is | Where it lives in your code |
|---|---|---|
| Goal | What the user asks for | The user's message |
| Instructions | Role, rules and limits | A string you write |
| LLM | Reasons about the next step | One API call per step |
| Tools | The only way to touch the real world (database, email, storage) | Python functions + their descriptions |
| Memory | Conversation so far, preferences, past tasks | A list at first, later a database |
| Loop | Repeat tool calls until the task is done | Your own while loop, or the framework's runner |

**The context window:** at every step the model sees one block of text: instructions, tool descriptions, memory and
history, the goal, and every tool result so far. It grows with each step and has a limit, so good agents trim long tool
results, summarize older steps and cap the number of steps. The model only knows what is in that window at that moment.

## The seven patterns, and when to use each

| # | Pattern | How it works | Use it when |
|---|---|---|---|
| 1 | Chain | Fixed steps; each output feeds the next; simple code checks between steps | The steps are the same every time |
| 2 | Routing | A small first call labels the request and sends it to a focused handler | Requests fall into clear categories |
| 3 | Tool loop | Think, call a tool, read the result, repeat until it can answer | You can't know the steps in advance (always cap the steps) |
| 4 | Reflection | A second call reviews the draft against a checklist; revise; 1–2 rounds | Quality matters and you can describe what good looks like |
| 5 | Plan, then execute | Write a plan, work through it, update the plan when a step fails | Multi-step tasks where you want to see the plan first |
| 6 | Parallel specialists | Independent parts run at the same time, then results are combined | The job splits into independent parts (faster, but more calls) |
| 7 | Human in the loop | The agent prepares the action; a person approves it | Anything that moves money, deletes data or speaks for your company |

Real systems combine them. Start with the simplest pattern that works, and add another only when you can name the
problem it solves.

## Prompts to try with any AI assistant

1. "I'm building an agent for a support inbox: order questions, refund requests and bug reports. Which of these patterns
   would you combine (chain, routing, tool loop, reflection, plan then execute, parallel specialists, human in the
   loop)? Explain where each one goes and why."
2. "List the tools this agent needs. Mark each one read-only or write, and say which write actions need a person to
   approve them."
3. "Walk through what the model's context contains at each step of this request: 'Where is my order 4812?' Include
   the instructions, tool descriptions, tool results and memory."
4. "Write a reviewer checklist of 4 items for refund replies, for a reflection step. Keep each item checkable."
5. "My single agent has 15 tools and keeps picking the wrong one. Propose a routing design with small focused handlers."

More courses: https://futurexskills.com
