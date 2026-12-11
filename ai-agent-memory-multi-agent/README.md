# AI Agent Memory and Multi-Agent Systems Explained

Resources for the FutureX Skills video. No code needed: the ideas work with any framework and any model.

## Agent memory

The model remembers nothing between calls: every API call starts blank. Memory is whatever your app sends back in
with each request.

| Kind | What it is | How you keep it under control |
|---|---|---|
| Short-term | The conversation: the whole list of messages goes with every request | Keep recent turns word for word, summarize older ones, trim tool results |
| Long-term | Facts that last ("always a window seat"), saved to a user profile in a database | Load the profile into the context at the start of the next session |
| Retrieval | Thousands of notes, tickets or documents, stored so you can search by meaning | Only the 2–3 relevant notes go into the context (the idea behind RAG) |

The model's own knowledge is learned in training: general, fixed, and possibly out of date. Your agent's memory is
about this user and this task, and it is updated every session.

**Three memory rules:** save only what's useful (preferences and decisions, not every word); let users see and delete
what you've stored; never store secrets like passwords, card numbers or API keys.

## Multi-agent systems

- **The problem:** one agent with three pages of instructions and 15 tools forgets rules, picks the wrong tool and is
  hard to test.
- **The fix:** a planner splits the task and hands each part to a specialist with one job and a few tools, then
  combines the results.
- **You gain:** short focused prompts, agents you can test one at a time, an easy way to add a specialist later.
- **You pay:** more model calls (cost), slower answers, harder-to-trace bugs, details lost in hand-offs.

## Tools and permissions

Tools are the only door to your real systems (CRM, SQL database, email, Slack, the cloud). MCP, the Model Context
Protocol, is one standard way to plug tools into any agent.

| Action | Rule |
|---|---|
| Read (look up an order, read a ticket) | Usually fine to automate |
| Write (refund, delete, send, deploy) | Ask a human first |
| Anything it doesn't need | No tool: if there's no tool, it can't do it |

**Rule of thumb:** start with one agent and a few tools. Split into multiple agents only when the single agent fails
in a way you can name.

## Prompts to try with any AI assistant

1. "Design the memory for a travel assistant: what goes in short-term memory, what gets saved to the user profile,
   and what should be searched by meaning? Give 3 examples of each."
2. "This chat history is getting too long. Summarize the older turns into two sentences and keep the last 4 turns
   word for word: <paste a conversation>"
3. "Which of these facts should an assistant save long-term, and which must it never store? <list of facts>"
4. "I have one trip-planning agent with 15 tools. Propose a planner + specialists design, and list the trade-offs
   in cost, speed and debugging."
5. "For a customer-support agent, list every tool it needs, mark each read or write, and say which writes need human
   approval."

More courses: https://futurexskills.com
