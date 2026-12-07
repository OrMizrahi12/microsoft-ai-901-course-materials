# Lesson 05-05: A client app for your agent

This folder holds the Python client app for Juniper Air's baggage desk agent (`baggage-desk-agent`). Instead of sending prompts to a bare chat deployment with an API key, the app opens your Foundry project with your Microsoft Entra ID sign-in, asks for a client tied to the agent by name, and keeps a traveler's follow-up questions in one service-side conversation.

## Files in this folder

- `ask_desk_agent.py` — the complete 23-line client app that signs in with `DefaultAzureCredential`, calls `baggage-desk-agent` by name, opens one conversation at the service, and runs two turns under that conversation's ID.
- `ask_agent_with_key.py` — the 15-line key attempt that is turned away with HTTP 400 and why (this agent's authenticated knowledge tool requires Microsoft Entra authentication, not an API key).
- `.env.example` — template showing the two environment variables read in this lesson (`FOUNDRY_KEY`, `PROJECT_ENDPOINT`). Your `.env` from lessons 04-04 and 04-06 already holds them.
- `requirements.txt` — the package versions used in this lesson.

## Prerequisites

Work inside your `juniper-desk` folder with your Python virtual environment `(.venv)` active and your `.env` file in place (never share `.env` or show it on screen). If your `azure-ai-projects` package is older than `requirements.txt`, update it with:

```bash
pip install -r requirements.txt
```

If you named your agent something other than `baggage-desk-agent`, put your agent's name on line 13 of `ask_desk_agent.py` (and line 10 of `ask_agent_with_key.py`).

## Follow-along steps

These step numbers match the numbered plates in the video. Steps 1 and 2 are optional.

### Step 1 — Write `ask_agent_with_key.py` (optional)

Create a new file `ask_agent_with_key.py` in `juniper-desk`, paste the 15 lines from `ask_agent_with_key.py` in this folder, and save (`Ctrl+S`). It uses the same `OpenAI` client and `FOUNDRY_KEY` that work for `desk-chat`, pointed at `PROJECT_ENDPOINT + "/openai/v1"`, with `baggage-desk-agent` passed via `extra_body`.

### Step 2 — Run with key (optional)

In your terminal with `(.venv)` active:

```bash
python ask_agent_with_key.py
```

Expected result: Azure returns `openai.BadRequestError: Error code: 400` stating that `Tools of type 'mcp' configured with authentication are not supported with API key authentication. Use Microsoft Entra authentication.` Notice the key got through to the project — this specific agent's authenticated knowledge tool requires a sign-in.

### Step 3 — Check your sign-in (`az login`)

Your Azure CLI sign-in from lesson 04-06 stays active on your computer, so `DefaultAzureCredential` picks it up without any key in your code. The same command works on Linux, Windows, and macOS if your sign-in ever expires:

```bash
az login
```

### Step 4 — Write `ask_desk_agent.py` (part 1)

Create a new file `ask_desk_agent.py` in `juniper-desk`, paste lines 1 to 14 of `ask_desk_agent.py` from this folder, and save. This opens the Foundry project with `DefaultAzureCredential()` and `allow_preview=True`, and asks the project for a client tied to `baggage-desk-agent` by name.

### Step 5 — Add one-question request

Add these three lines at the bottom of `ask_desk_agent.py` (lines 15 to 17) and save:

```python
question = input("Sam: ")
response = client.responses.create(input=question)
print(textwrap.fill("Agent: " + response.output_text, 72))
```

Notice the request names no model and passes no instructions: the agent brings its own model, instructions, tools, and policy search.

### Step 6 — Ask Sam's first question

Run the app in your terminal:

```bash
python ask_desk_agent.py
```

At the `Sam: ` prompt, paste Sam's question and press Enter:

```text
My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
```

Expected output (exact wording varies between runs): the agent searches the baggage policy and answers that Sam may buy essentials and be reimbursed up to $60 a day for up to five days with itemized receipts, and asks for his bag tag or report number.

### Step 7 — Ask follow-up (no conversation)

Run `python ask_desk_agent.py` again and type Sam's seven-word follow-up:

```text
Is that per day or in total?
```

Expected output (exact wording varies): the agent asks Sam to clarify what he is asking about. Each run of the script starts a new program and a new request with no link to the previous run.

### Step 8 — Add conversation ID and `ask()`

In `ask_desk_agent.py`, replace lines 15 to 17 with lines 15 to 23 from `ask_desk_agent.py` in this folder, and save (`Ctrl+S`). The updated script opens a conversation once at the service (`client.conversations.create()`), prints its ID, wraps the request in an `ask(question)` function passing `conversation=conversation.id`, and calls `ask()` twice.

### Step 9 — Run two turns, one conversation

Run `python ask_desk_agent.py` again:

1. The app prints a conversation ID at the top (`Conversation: conv_...`).
2. At the first `Sam: ` prompt, paste Sam's question from Step 6 and press Enter.
3. At the second `Sam: ` prompt, type `Is that per day or in total?` and press Enter.

Expected output (exact wording varies): on turn 2, the agent answers directly that the $60 essentials allowance is **per day** with receipts required, building straight on turn 1 because the service kept the earlier turns under that conversation ID.

## Conversation design takeaway

When multiple travelers write to the desk at the same time (such as Sam and Inés), open **one conversation per traveler** and send each new question with **that traveler's conversation ID**:

- One shared conversation for the whole desk mixes every traveler's turns together.
- A new conversation per question breaks follow-ups, just like Step 7.
- Passing only a traveler's name without a conversation ID tells the agent who is writing, not what was already said.
