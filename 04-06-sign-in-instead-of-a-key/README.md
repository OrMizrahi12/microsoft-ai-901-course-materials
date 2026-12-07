# Lesson 04-06: Sign in instead of a key

This folder contains the signed-in version of the Juniper Air baggage desk chat app. Instead of reading an API key from `.env`, the app opens your Foundry project at its **project endpoint** using the **Foundry SDK** and proves who is asking with **DefaultAzureCredential** (using the sign-in left by the **Azure CLI**).

## Files in this folder

- `ask_desk_signed_in.py` — the complete 24-line chat app using sign-in instead of a key
- `.env.example` — template showing all three environment variable names (`FOUNDRY_ENDPOINT`, `FOUNDRY_KEY`, `PROJECT_ENDPOINT`)
- `requirements.txt` — the exact package versions used in this lesson

## Prerequisites

Make sure you are in your `juniper-desk` folder with your Python virtual environment `(.venv)` active, and that `system-prompt.txt` (from Lesson 04-04) and `.env` are in the same folder.

## Follow-along steps

These step numbers match the numbered plates in the video.

### Step 1 — Copy your Project endpoint from Foundry

1. Open your project (`juniper-desk`) in Microsoft Foundry and go to its **Home** page.
2. Find **Project endpoint** (beside **Azure OpenAI endpoint**). Its address ends in your project's name (`/api/projects/juniper-desk`).
3. Click the **Copy** button beside **Project endpoint**.

### Step 2 — Add `PROJECT_ENDPOINT` to `.env`

Open your local `.env` file, add a line for the project endpoint, paste the address you copied (with no trailing `/`), and save:

```dotenv
PROJECT_ENDPOINT=https://<your-resource>.services.ai.azure.com/api/projects/juniper-desk
```

Keep `FOUNDRY_ENDPOINT` and `FOUNDRY_KEY` in `.env` if you still run `ask_desk_with_key.py`. The new file (`ask_desk_signed_in.py`) never reads `FOUNDRY_KEY`. Never share your `.env` file or commit it to source control.

### Step 3 — Install the Foundry SDK and sign-in library

With `(.venv)` active in your terminal (same command on Linux, Windows, and macOS):

```bash
pip install azure-ai-projects azure-identity
```

To install the exact versions used in this lesson:

```bash
pip install -r requirements.txt
```

### Step 4 — Copy the key app to a new file

Linux, macOS, and PowerShell:

```bash
cp ask_desk_with_key.py ask_desk_signed_in.py
```

Windows Command Prompt (`cmd`):

```cmd
copy ask_desk_with_key.py ask_desk_signed_in.py
```

### Step 5 — Replace the client setup lines

Open `ask_desk_signed_in.py` and replace lines 4 to 10 (the `OpenAI` import, comment, and key-based client) with lines 4 to 12 of `ask_desk_signed_in.py` in this folder:

```python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()  # reads the project endpoint from the .env file
project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()
```

### Step 6 — Update the request parameters

Replace the two message lines (now lines 19 and 20) so the system prompt travels in `instructions=` and the traveler's question travels in `input=`:

```python
    instructions=system_prompt,
    input=question,
```

Save the file (`Ctrl+S` / `Cmd+S`).

### Step 7 (optional) — Run before signing in

Run the app before installing the Azure CLI or signing in to see the list of places `DefaultAzureCredential` checks:

```bash
python ask_desk_signed_in.py
```

It prints `Client ready for: ...`, then stops after you enter a question because no sign-in exists on the computer that code can use (your browser's sign-in belongs only to the browser).

### Step 8 — Install the Azure CLI

- **Ubuntu / Debian:**
  ```bash
  curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
  ```
- **Windows:**
  ```powershell
  winget install --exact --id Microsoft.AzureCLI
  ```
  After installing on Windows, open a **new** terminal window and activate `.venv` again.
- **macOS:**
  ```bash
  brew install azure-cli
  ```

### Step 9 — Check the install

Same command on every operating system:

```bash
az version
```

Confirm `"azure-cli"` appears in the output.

### Step 10 — Sign in from the terminal

```bash
az login
```

Press Enter. Your browser opens Microsoft's sign-in page — pick the account you use for the Azure portal. Back in the terminal, the Azure CLI lists your subscriptions; press Enter to keep the default. Keep that subscription list off any shared screen or screenshot because it contains account IDs.

If no browser opens (for example over SSH or on a headless machine), use the device-code flow:

```bash
az login --use-device-code
```

### Step 11 — Run the signed-in app

```bash
python ask_desk_signed_in.py
```

At the `Traveler:` prompt, paste Sam's question:

```text
My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
```

Expected output (exact wording of the reply can vary slightly):

```text
Client ready for: https://<your-resource>.services.ai.azure.com/api/projects/juniper-desk/openai/v1/
Traveler: My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
Desk: I'm sorry your bag did not arrive. Please send me your report
number and bag tag number. A person on our baggage desk team will check
and get back to you.
```

## Sharing the app with another team member

Your own account received permission on the project when you created it. When another team member runs `ask_desk_signed_in.py` on their own computer, they need two things:

1. **Their own sign-in:** install the Azure CLI and run `az login` with their own Microsoft Entra ID account (never share your `.env` key or sign in with your account on their machine).
2. **A role on the project:** the project's owner assigns their account the **Foundry User** role on the project (**Access control (IAM)** > **Add role assignment**).

Each request then carries that person's own identity, and removing one role stops only that person.

## When a step fails

- **`AzureCliCredential: Azure CLI not found on path`** — Complete Step 8, then open a new terminal window and reactivate `.venv`.
- **`AzureCliCredential: Please run 'az login' to set up an account`** — Run Step 10 (`az login`). A sign-in expires over time, so run `az login` again when it runs out.
- **`PermissionDenied` (403)** — The signed-in account has no role on the project. Ask the project owner to assign it **Foundry User** under **Access control (IAM)** > **Add role assignment**.
- **`KeyError: 'PROJECT_ENDPOINT'`** — Complete Step 2 and confirm `.env` is saved in the same folder where you run Python.
- **Tenant mismatch error** — Run `az login --tenant <tenant-id>` using the tenant shown for your project in the Azure account picker.

## Practice decision question

**Scenario:** Rosa's two people will run `ask_desk_signed_in.py` on the desk's two computers. Priya wants every question it sends to name the person who asked it.

**Question:** What must each of them do before the app answers?

- **A.** Copy Alex's `.env`, with key 1 in it, onto their computer.
- **B.** Install the Azure CLI, run `az login` with their own account, and have the Foundry User role on the project.
- **C.** Let Alex run `az login` once on their computers, with Alex's account.
- **D.** Nothing: the file holds no key, so it runs on any computer.

**Answer: B.**

- **Why B is right:** `DefaultAzureCredential` finds each person's own sign-in, so every request names them. The **Foundry User** role allows them to use the project, and removing one person's role stops only that person.
- **Why A is wrong:** `ask_desk_signed_in.py` never reads `FOUNDRY_KEY`, and a shared key answers for anyone without naming who sent the request.
- **Why C is wrong:** Every request would go out as Alex, so compliance could not tell who asked, and both computers would stop working when Alex's sign-in expires.
- **Why D is wrong:** No key does not mean no lock. Without a sign-in on that computer that `DefaultAzureCredential` can find — and a role on the project — the app cannot reach the model.
