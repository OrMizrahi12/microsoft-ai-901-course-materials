# 04-07 Your app so far, and exam practice for modules 3 and 4

Your baggage desk app now runs from your own folder, opens your Foundry project at its project endpoint, proves who is asking with the sign-in already on your computer (`DefaultAzureCredential` + Azure CLI), and sends `desk-chat` the desk's rules and one traveler's question. Nothing in that request holds a key, and nothing in that request holds the baggage policy yet.

## What to remember: one request, part by part
- **The app is a client.** It sends a request to your endpoint; the deployment in Azure writes the answer and sends it back.
- **Project endpoint.** `AIProjectClient` opens your Foundry project at the project's own address (read from `.env`), then hands back a client for its models.
- **Your own sign-in.** `DefaultAzureCredential` looks in set places on your computer (including the Azure CLI sign-in from `az login`), gets a pass from Microsoft Entra ID, and checks your role on the project — no key in code or `.env`.
- **Deployment name.** The request names `desk-chat` (the name you gave your deployment), not `gpt-4.1-mini` (the maker's name, which returns 404 deployment not found).
- **Responsible AI on the path.** The sign-in supports **privacy and security** (no shared key); the desk's rules support **accountability** (a person on the desk team decides every claim); printing a clear notice before the traveler types supports **transparency** (telling people they are writing to an AI assistant).

## Your turn: change the app, alone

Change the desk's app alone: make a copy of `ask_desk_signed_in.py` named `ask_desk_try.py`. In the copy, right above the line that asks for the traveler's question, add two lines that print: `You are writing to Juniper Air's AI assistant.` and `A person on the desk team decides every claim.` Save, run the copy and paste Claire's question: `This is my fourth day without my bag. When will Juniper Air declare it lost?` **The screen to end on:** the terminal with the two lines printed above `Traveler:`, Claire's question and the desk's reply. Your copy reads no key: it uses the sign-in you made with `az login`, and the original app stays as it was.

### Steps (the same numbers as the video's plates)

Work in your `juniper-desk` folder, with `(.venv)` in the terminal's prompt.

1. Copy the app: `cp ask_desk_signed_in.py ask_desk_try.py` (in Command Prompt: `copy ask_desk_signed_in.py ask_desk_try.py`).
2. Open `ask_desk_try.py` in VS Code and put the cursor at the start of the line `question = input("Traveler: ")` (line 16).
3. Above that line, add two lines that print:
   ```python
   print("You are writing to Juniper Air's AI assistant.")
   print("A person on the desk team decides every claim.")
   ```
   Save the file.
4. Run the copy: `python ask_desk_try.py`
5. At `Traveler: `, paste Claire's question (`claire-question.txt`) and end on the reply:
   `This is my fourth day without my bag. When will Juniper Air declare it lost?`

The screen to end on: `Client ready for:` and your project's address, then your two lines, then `Traveler:` with Claire's question, then `Desk:` and the reply. The reply's words may differ from the video's; your two lines never do, because your code prints them, not the model.

If the run stops with a list of places `DefaultAzureCredential` looked, sign in again with `az login`: a sign-in runs out after a while.

## Files
- `practice-questions.md`: five exam-style practice questions for Modules 3 and 4, with every option explained.
- `ask_desk_try.py`: the finished 26-line solution for your solo task.
- `claire-question.txt`: Claire's question for step 5.
