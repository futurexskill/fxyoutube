# AI Engineer Roadmap 2026: Skills, Tools and Projects

Companion notes for the FutureX Skills video "AI Engineer Roadmap 2026: Skills, Tools and Projects".

## Key points

**What the job is:** most AI engineers don't train giant models. They take a model someone else trained, connect it to their own data and tools, ship it as an API or an app, measure it, and keep it running. Most of the work is everything around the model.

**The skill stack (6 layers, bottom to top)**

| Layer | What to learn |
|---|---|
| Foundations | Python, how models learn, how to measure them (metrics) |
| Serving | APIs, the cloud, serverless |
| MLOps | experiment tracking, a model registry, safe rollouts |
| LLM apps | model APIs, prompts, structured output |
| Agents | tools, memory, design patterns |
| Quality | tests, limits, security, cost |

**Good next topics:** answers from your own documents (retrieval: search first, then answer) · evaluation at scale (hundreds of test cases, scored automatically) · agents for real users (sign-in, limits, monitoring, approvals) · one cloud in depth (the one your team already uses).

**A 90-day plan**
- Month 1: three small builds. A chatbot with memory, an agent with two tools, question answering over your own documents.
- Month 2: one real project. Real data or real users, deployed, with tests, logs and a cost budget per task.
- Month 3: polish it and share it. A one-page design, your test score, the cost per task, what failed, and a short demo.

**A portfolio that shows judgment:** one project shown properly beats a pile of tutorial copies. Show the problem and who it's for, the design, the test score before and after your changes, the cost per task, and what failed and how you fixed it.

**Stay sharp:** use AI to go faster, but stay the one who decides. Review every output, write the key parts yourself sometimes, and be able to explain why your system works. Go deep on one model provider and one agent framework, skim release notes monthly, and rerun your test set before switching models.

## Prompts to plan your own roadmap

Paste these into any AI assistant.

1. **Skill check**
   > Here are the 6 layers of the AI engineer skill stack: foundations, serving, MLOps, LLM apps, agents, quality. Ask me 3 short questions per layer to find out where I stand, one layer at a time. At the end, rate each layer 0–3 and tell me which two to work on first.

2. **Your 90-day plan**
   > I have about [N] hours a week. Build me a 90-day plan: month 1 = three small builds (a chatbot with memory, an agent with two tools, question answering over my own documents), month 2 = one real project with tests, logs and a cost budget per task, month 3 = polish and share. Give weekly goals and a "done" check for each week.

3. **Project idea**
   > Suggest 5 AI project ideas for [my field / my job] that use real data or real users, can be deployed for free or cheaply, and can be measured with a test set of 50–100 cases. For each: the user, the data, the metric, and the riskiest part.

4. **Portfolio write-up**
   > Turn these notes about my project into a one-page write-up with these sections: the problem and who it's for, the design (one diagram description), the test score before and after my changes, the cost per task, what failed and how I fixed it. Notes: [paste]
