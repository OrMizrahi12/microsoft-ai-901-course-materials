# 05-01 What an agent is, and when a chat model is not enough

Sam sent three receipts while his checked bag was missing: $64.20 on Saturday, $41.75 on Sunday, and $58.10 on Monday. Juniper Air's policy pays up to $60 a day, and what is over the limit on one day is not carried to another, so the team can consider $159.85.

In this lesson we send that same message to two pages in Microsoft Foundry that share the exact same model (`desk-chat`) and the exact same instructions: desk-chat's chat playground with no tool, and an agent with one tool that can write and run a small program. Watching what happens on the page shows what an agent is made of, how tools split into two kinds, and how to decide when a chat model is enough and when a desk job needs an agent.

## What to remember

- **An agent** is a model with standing instructions and tools it can use. For each message, the model decides whether to use a tool before writing its reply.
- **Agent tool:** something an agent can use to get information or to do a task, such as a search or a calculator.
- **Knowledge tool:** an agent tool that brings information the model does not have, such as a web search or a search in an airline's baggage policy.
- **Action tool:** an agent tool that does something or changes state, such as writing and running a small program, sending an email, or booking a delivery.
- **The step above the reply:** when an agent uses a tool, its run shows that step before the reply. When the next message has nothing to look up or work out (like rewriting the total for Sam in two short sentences), the same agent replies with no step.

## For the exam

Exam AI-901 draws the line between a chat model and an agent in one question: **does it only answer, or does it use tools to finish a task?**

- If a job only needs text written from the message and instructions, a chat model is enough.
- If a job needs information the model does not have, look for a **knowledge tool**.
- If a job needs something worked out, sent, booked, or changed, look for an **action tool**.
- A longer system prompt or a larger model still only writes text — neither can look up fresh facts or take an action by itself.

## Files

- `agent-parts-card.md`: a one-page reference card covering the three parts of an agent, knowledge tools vs action tools, and the decision rule for chat model vs agent.

This lesson has nothing to install or run.
