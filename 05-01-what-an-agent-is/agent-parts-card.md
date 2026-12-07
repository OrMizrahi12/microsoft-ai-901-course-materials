# Agent parts and decision card

Use this card to tell a chat model from an agent and to pick the right kind of tool for a job.

## What an agent is made of

An agent puts three parts inside one frame:

1. **Model** — reads the message, decides whether a tool is needed, and writes the reply (for example, `desk-chat`).
2. **Instructions** — the standing text sent ahead of every message that sets the role and rules (the desk's system prompt).
3. **Tools** — things the agent can call when writing text alone is not enough.

When a message arrives:
- **Tool needed:** message -> model -> asks tool -> tool returns result -> model writes reply from the result.
- **No tool needed:** message -> model -> reply directly (no tool step).

## Two kinds of agent tool

| Kind | What it does | Examples |
|---|---|---|
| **Knowledge tool** | Brings information the model does not have | Web search; searching a company's policy or open reports |
| **Action tool** | Does something or changes state | Writing and running a small program to check numbers; sending an email; booking a delivery |

Ask: **does this tool bring information, or does it change or do something?**

## Chat model or agent?

| Question about the job | What it needs | Why |
|---|---|---|
| Only rewrites, summarizes, or drafts text from what is already in the message? | **Chat model** | No external information or action is needed. |
| Needs up-to-date facts or the organization's own documents? | **Agent + knowledge tool** | Instructions shape tone and rules; a knowledge tool brings the facts. |
| Needs a calculation checked by code, a message sent, or a booking made? | **Agent + action tool** | Text alone cannot execute code or change another system. |

## Common traps to watch for

- **"Make the system prompt longer."** Instructions shape what the model writes; words alone cannot look up a live page or book a delivery.
- **"Switch to a larger model."** A larger chat model still only writes text one token at a time. It does not gain tools by being larger.
- **"An agent uses its tools on every turn."** An agent decides per message. On a plain rewrite, it skips its tools and answers straight away.
