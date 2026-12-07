# 04-03 How an app reaches your model: client, endpoint and key

When a short Python file on your own computer asks `desk-chat` a question, the model does not run inside that file. The program writes the question as JSON text, sends it over the internet to your project's endpoint in Azure, and includes your project's API key so Azure knows the request is yours. `desk-chat` writes the answer in Azure and sends it back.

## Files in this folder

- `desk_request.py` — A 21-line program that sends Sam's question to `desk-chat` and prints the destination address, HTTP status, and reply. It uses only libraries that come with Python, so nothing needs to be installed.
- `sam_request.json` — The JSON request body containing the desk's system prompt, Sam's question as the user prompt (with no earlier turns), and the 300-token output cap.

## Request map

```text
Your computer                         the internet        Azure (Sweden Central)
+---------------------------+                             +------------------------------------+
| Playground (a web page)   |                             | Foundry resource: juniper-desk-xxxx|
|                           |                             |                                    |
| desk_request.py           |    Request (JSON)           |  Endpoint                          |
| (your app)                | --------------------------->|  (Azure OpenAI web address)        |
|                           |   System prompt             |    Checks: api-key header          |
|                           |   Conversation history:     |    - valid   -> passes to model    |
|                           |     none (a new chat)       |    - invalid -> 401 refused        |
|                           |   User prompt (Sam)         |           |                        |
|                           |   max_output_tokens: 300    |           v                        |
|                           |   Header: api-key           |  desk-chat                         |
|                           |                             |  (writes the answer)               |
|                           |    Answer (JSON)            |           |                        |
|                           | <---------------------------+-----------+                        |
|                           |   Status 200 (it worked)    |                                    |
+---------------------------+                             +------------------------------------+
```

| Part | Role | Where to find it |
|---|---|---|
| **Client application** | A program that asks a service to do work for it (both the Foundry playground and `desk_request.py` are clients). | Your browser or `desk_request.py` in `~/juniper-desk` |
| **API** | The fixed set of requests a service accepts and the fixed set of answers it gives back. | Defined by Azure OpenAI (`/responses`) |
| **Endpoint** | The web address where a service waits for requests. | Foundry project **Home** -> **Azure OpenAI endpoint** (`https://<your-resource>.openai.azure.com/openai/v1`) |
| **API key** | A secret text that only you and Azure know, proving a request is yours. | Foundry project **Home** -> **API key** (dots + copy button) |
| **REST** | The common way programs talk over the web: send a request to a web address and receive an answer back. | HTTP `POST` to `<endpoint>/responses`; status `200` means it worked, `401` means refused |
| **JSON** | Text written as names paired with values inside curly brackets. | `sam_request.json` and the reply body |

**Rule for the API key:** A key works for whoever holds it. Never show it on a screen, never paste it into a file you share, and never commit it to a repository. In this lesson you paste it into a hidden terminal prompt that shows nothing on screen.

## Before step 1

Make sure `(.venv)` appears at the start of your terminal prompt in `juniper-desk`. If it does not:

- **macOS / Linux:** `cd juniper-desk` then `source .venv/bin/activate`
- **Windows (PowerShell):** `cd juniper-desk` then `.venv\Scripts\activate`

## The steps

The numbers match the plates in the video. When a numbered plate appears, pause and do that step.

1. Open `desk-chat`'s playground in Microsoft Foundry (with the desk's instructions in the Instructions box), paste Sam's question (`My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?`), and press **Enter**.
2. Go to your project's **Home** page in Foundry and copy the **Azure OpenAI endpoint** using its copy button.
3. Copy `desk_request.py` and `sam_request.json` from this folder into your `juniper-desk` folder.
4. Open `desk_request.py` in VS Code, select the placeholder `<paste your Azure OpenAI endpoint here>` between the quotes on line 8, paste your endpoint over it, and press **Ctrl+S** (or **Cmd+S**) to save. (Keep the quotes and do not add a trailing slash; line 9 appends `/responses`.)
5. Back on your project's **Home** page in Foundry, copy the **API key** using its copy button (the dots stay dots; do not click the eye button).
6. In the terminal with `(.venv)` active, run:
   ```bash
   python desk_request.py
   ```
   At the prompt `Paste your API key (it stays hidden):`, paste your key and press **Enter** (nothing appears on screen as you paste):
   - **Linux:** `Ctrl+Shift+V`
   - **Windows:** right-click or `Ctrl+V`
   - **macOS:** `Cmd+V`

   Expected output (your resource name will match your own project, and the exact wording of the three-sentence answer varies slightly each run):
   ```text
   Sent to: https://<your-resource>.openai.azure.com/openai/v1/responses
   Status: 200
   Answer:
   I'm sorry your bag did not arrive. Please send me your report number or
   bag tag number so we can look into it. I can only help with bags, so a
   person on our baggage desk team will help with any expense questions.
   ```
7. *(Optional — if you like)* In Foundry, open **Models** -> **desk-chat** -> **Monitor** (Last Day). Within a couple of minutes, **Total requests** rises by 1, counting your script's request just like the playground's.
8. *(Optional — if you like)* Run `python desk_request.py` again and type any made-up text at the hidden key prompt, then press **Enter**. Python prints a traceback whose last line is:
   ```text
   urllib.error.HTTPError: HTTP Error 401: PermissionDenied
   ```
   Status `401` means the request was refused at the endpoint before `desk-chat` ever saw the question.
