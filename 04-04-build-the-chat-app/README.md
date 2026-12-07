# Lesson 04-04: Build the chat app

Build a small Python chat app (`ask_desk_with_key.py`) that sends Juniper Air's baggage desk instructions and a traveler's question to your `desk-chat` deployment through the `openai` SDK, keeping your endpoint and API key outside the code in a `.env` file.

## Files in this folder

- `ask_desk_with_key.py` — the finished 22-line chat app (`model="desk-chat"` on line 16).
- `.env.example` — placeholder settings file showing the two environment variables (`FOUNDRY_ENDPOINT` and `FOUNDRY_KEY`).
- `system-prompt.txt` — the baggage desk's standing instructions.
- `requirements.txt` — pinned library versions (`openai==3.65.0`, `python-dotenv==1.2.4`).

> **Keep `.env` private:** never share your `.env` file, never paste your API key into code, and never show your key on a screen.
>
> **macOS note:** Finder hides filenames that start with a dot (such as `.env` and `.env.example`). Press `Cmd + Shift + .` to show them in Finder. VS Code shows dotfiles automatically.

## Follow-along steps

Run all terminal commands in your `juniper-desk` folder with your virtual environment active (`(.venv)` at the start of the prompt).

1. **Install the two libraries:**
   ```bash
   pip install openai python-dotenv
   ```
   (Same command on Windows, macOS, and Linux. To install the exact versions used in the lesson, run `pip install -r requirements.txt`.)

2. **Check what is installed:**
   ```bash
   pip list
   ```
   Confirm `openai` and `python-dotenv` appear in the list (along with the supporting libraries they depend on).

3. **Add the lesson's two starter files:**
   Copy `.env.example` and `system-prompt.txt` into your `juniper-desk` folder.

4. **Create your `.env` file from the example:**
   - macOS / Linux / PowerShell:
     ```bash
     cp .env.example .env
     ```
   - Windows Command Prompt:
     ```cmd
     copy .env.example .env
     ```

5. **Fill in `.env`:**
   Open `.env` in VS Code and replace the two placeholders with:
   - `FOUNDRY_ENDPOINT`: your Azure OpenAI endpoint ending in `/openai/v1` (from your project's Home page in Microsoft Foundry, or line 8 of `desk_request.py`).
   - `FOUNDRY_KEY`: your API key (use the copy button on the project's Home page).
   Save `.env` and close its tab. Never share this file.

6. **Create `ask_desk_with_key.py` (first part):**
   Create a new file named `ask_desk_with_key.py` in `juniper-desk`, add lines 1–11 from the kit's `ask_desk_with_key.py`, and save (`Ctrl+S` / `Cmd+S`).

7. **Test that the client loads your settings:**
   ```bash
   python ask_desk_with_key.py
   ```
   Expected output:
   ```text
   Client ready for: https://<your-resource>.openai.azure.com/openai/v1/
   ```

8. **Add the request and model line:**
   Add lines 13–22 of `ask_desk_with_key.py` under the first part and save.

9. **(Optional) Try the model's own name first to see the refusal:**
   Temporarily set line 16 to `model="gpt-4.1-mini",`, save, run `python ask_desk_with_key.py`, and paste Sam's question at `Traveler: `:
   ```text
   My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
   ```
   Expected result: `Client ready for: ...` prints at the top, followed by `openai.NotFoundError: Error code: 404 - The API deployment for this resource does not exist.`

10. **Name your deployment on line 16:**
    Change line 16 to `model="desk-chat",` (or whatever name you gave your own deployment in Microsoft Foundry) and save (`Ctrl+S` / `Cmd+S`).

11. **Run the app with Sam's question:**
    ```bash
    python ask_desk_with_key.py
    ```
    Paste Sam's question at `Traveler: `:
    ```text
    My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
    ```
    Expected output (exact wording varies slightly from run to run):
    ```text
    Client ready for: https://<your-resource>.openai.azure.com/openai/v1/
    Traveler: My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?
    Desk: I'm sorry your bag did not arrive. Please send me your report
    number and bag tag number. A person on our baggage desk team will check
    and get back to you.
    ```

12. **(Optional) Ask your own question:**
    Run `python ask_desk_with_key.py` again and try a question about money, such as:
    ```text
    Will you pay me back for a new shirt?
    ```
    The assistant should make no payment promise, ask for a report number, and refer the claim to a person on the baggage desk team. Each run starts a fresh chat with no memory of earlier runs.
