# 04-05 Keep the key safe: keys, sign-in and Key Vault

An API key is only text: anyone who holds a copy of it can send requests to your Foundry resource under no name at all, and the only way to stop a leaked copy is to regenerate the key and replace it in every place that uses it. This lesson shows why a key works for anyone who holds it, how to take a leaked key back, and how to choose between a key and a sign-in.

## Files in this folder

- `key-safety-card.md` — One-page decision and reference card comparing API keys, Microsoft Entra ID sign-in, role-based access control (RBAC), managed identity, and Azure Key Vault.
- `practice-question.md` — The lesson's exam-style decision question, with every option explained.

## The rule in one line

> **Takes a sign-in:** give the identity a role, no key. **Only a key:** keep it in Azure Key Vault.

## Before step 1

Make sure `(.venv)` appears at the start of your terminal prompt in `juniper-desk` (with `ask_desk_with_key.py` and your `.env` from lesson 04-04):

- **macOS / Linux:** `cd juniper-desk` then `source .venv/bin/activate`
- **Windows (PowerShell):** `cd juniper-desk` then `.venv\Scripts\activate`

## The steps

The numbers match the plates in the video. Steps 1 and 2 are safe to try right away. Steps 3 to 7 are optional ("if you like") — remember that regenerating Key 1 in step 4 stops your own app until you paste the new key into `.env` in step 7.

1. Run your desk app from `juniper-desk` with `(.venv)` active:
   ```bash
   python ask_desk_with_key.py
   ```
   Paste Sam's question (`My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?`) at the `Traveler:` prompt and press **Enter** to confirm the desk answers using Key 1 from `.env`.
2. Open the **Azure portal** -> your Foundry resource (`juniper-desk-xxxx`) -> **Resource Management** -> **Keys and Endpoint**. See **KEY 1** and **KEY 2** (both hidden). Use the copy button next to **KEY 1** to copy it to the clipboard — never click **Show Keys**.
3. *(Optional — if you like)* Open a second terminal window in a separate folder (or on another computer) that holds only lesson 04-03's `desk_request.py` (with your endpoint on line 8 and no key) and `sam_request.json` — no `.env` and no virtual environment. Run it with your computer's own Python:
   - **Linux / macOS:** `python3 desk_request.py`
   - **Windows:** `python desk_request.py`

   Paste Key 1 at the hidden prompt (`Ctrl+Shift+V` on Linux, `Ctrl+V` or right-click on Windows, `Cmd+V` on macOS) and press **Enter**. Azure returns `Status: 200` and Sam's answer.
   *(In the video, a second local account on the same computer stands in for anyone a key can reach; a separate folder shows the same thing.)*
4. *(Optional — if you like, and then complete steps 5 to 7)* On **Keys and Endpoint** in the Azure portal, click **Regenerate Key1** in the top bar and confirm **Yes**. Wait for the **"Successfully regenerated the key."** notice.
5. *(Optional)* In the second folder/terminal, press **Up** and **Enter**, and paste the **old** Key 1 at the hidden prompt. Azure refuses it with `urllib.error.HTTPError: HTTP Error 401: PermissionDenied`.
6. *(Optional)* Back in `juniper-desk`, press **Up**, **Enter**, and paste Sam's question into `python ask_desk_with_key.py`. Your own app is refused too (`openai.AuthenticationError: Error code: 401 - Access denied due to invalid subscription key...`), because `.env` still holds the old Key 1.
7. *(Optional)* On **Keys and Endpoint**, click the copy button beside the **new** **KEY 1**, paste it over the old value in `.env` (off screen, never committed or shared), and save. Run `python ask_desk_with_key.py` again: the desk answers.
