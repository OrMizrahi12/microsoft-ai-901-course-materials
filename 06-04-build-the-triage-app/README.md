# Lesson 06-04: Build the triage app — text analysis in code

This folder contains the finished Python triage app, the ten sample traveler messages, the package list, and the environment variable template for Lesson 06-04 of **Microsoft AI-901: Azure AI Fundamentals**.

> **Sign-in note:** `triage_message.py` uses your existing Azure CLI sign-in from Lesson 04-06 (`az login`) through `DefaultAzureCredential` for **both** Azure Language and Microsoft Foundry (`desk-chat`). It reads **no API key** at all. Keep your `.env` file private and never share it or open it on screen.

## Files in this kit

- [`triage_message.py`](triage_message.py) — the complete 51-line triage app as it ends the lesson.
- [`requirements.txt`](requirements.txt) — the Python libraries used by the app (`azure-ai-textanalytics==5.4.0` added alongside the libraries installed in Module 4).
- [`.env.example`](.env.example) — template showing the two environment variables `triage_message.py` reads (`PROJECT_ENDPOINT` and `RESOURCE_ENDPOINT`).
- `inbox/` — ten sample traveler messages (`01-sam-whitaker.txt` through `10-ben-carter.txt`). Every name, address, phone number, email address, and passport number in `inbox/` is made up for this course.

---

## Follow-along steps (Steps 01–13)

Run every command inside your `juniper-desk` folder with your Python virtual environment `(.venv)` active and your Azure CLI session signed in (`az login`). Every step works the same way on Windows, macOS, and Linux.

1. **Step 01 / 13 — Copy `inbox/` into `juniper-desk`:** Copy the `inbox/` folder (all ten `.txt` files) from this kit into your `juniper-desk` folder. Open `inbox/02-ines-castillo.txt` in Visual Studio Code to read Inés's Spanish message.
2. **Step 02 / 13 — Copy your resource's address:** In Microsoft Foundry, open your `juniper-desk` project's **Home** page and look under **Azure OpenAI endpoint** to confirm your Foundry resource name (for example `juniper-desk-<xxxx>`). Ready-made Foundry Tools such as Azure Language answer at that same resource name ending in `cognitiveservices.azure.com/`:
   ```text
   https://<your-foundry-resource>.cognitiveservices.azure.com/
   ```
3. **Step 03 / 13 — Add `RESOURCE_ENDPOINT` to `.env`:** Open your private `.env` file in `juniper-desk` (next to the `PROJECT_ENDPOINT` line from Lesson 04-06), add a new line with your resource address, and save. Never share `.env`:
   ```env
   RESOURCE_ENDPOINT=https://<your-foundry-resource>.cognitiveservices.azure.com/
   ```
4. **Step 04 / 13 — Install Azure Language's Python library (`(.venv)` on):**
   ```bash
   pip install azure-ai-textanalytics
   ```
   *(Text analytics was the service's earlier name, which is why the package still uses it.)*
5. **Step 05 / 13 — Create `triage_message.py` with Part 1:** Create a new file named `triage_message.py` in `juniper-desk`, paste lines 1–15 and lines 22–25 from [`triage_message.py`](triage_message.py) (the imports, `load_dotenv()`, shared `DefaultAzureCredential()`, `language_client`, and `detect_language`), and save.
6. **Step 06 / 13 — Run Part 1 on Inés's and Camille's messages:**
   ```bash
   python triage_message.py inbox/02-ines-castillo.txt
   ```
   Expected output: `Language:  Spanish`.
   Then press `Up`, press `Ctrl+W` to remove the last path, and run on `inbox/04-camille-laurent.txt` (`Language:  French`).
7. **Step 07 / 13 — Add the personal-details block with defaults:** Append these seven lines at the bottom of `triage_message.py` and save:
   ```python
   details = language_client.recognize_pii_entities(
       [text],
       language=detected.iso6391_name,
   )
   hidden = details[0].redacted_text
   print(textwrap.fill("Hidden:    " + hidden, 72))
   ```
8. **Step 08 / 13 — Run with defaults on Hannah's message:**
   ```bash
   python triage_message.py inbox/05-hannah-brooks.txt
   ```
   Inspect the `Hidden:` block carefully: with no category filter, Azure Language checks every category it knows, replaces `navy` with `****` (`Organization`), and leaves the leading `K` of Hannah's passport number visible (`K*******`) while hiding the seven digits as a phone number.
9. **Step 09 / 13 — Replace the call with `categories_filter`:** Select the four-line `recognize_pii_entities` call (lines 22–25 in the Part 2 file) and replace it with lines 27–33 of [`triage_message.py`](triage_message.py), defining `private_kinds = ["Person", "Address", "PhoneNumber", "Email", "USUKPassportNumber"]` and passing `categories_filter=private_kinds`. Save the file.
10. **Step 10 / 13 — Re-run on Hannah's message:**
    ```bash
    python triage_message.py inbox/05-hannah-brooks.txt
    ```
    Confirm `navy backpack`, `flight 274`, `JA 8700`, and `R-1004` are all readable again while Hannah's name, home address, phone number, email, and passport digits are starred (`K*******` still leaves the leading letter in view, so a person on the team still reviews stored cases).
11. **Step 11 / 13 — Add the Foundry project and model client:** On the blank line right under `language_client`, insert lines 16–20 of [`triage_message.py`](triage_message.py) (`AIProjectClient` using `PROJECT_ENDPOINT` and the same shared `credential`, plus `model_client = project.get_openai_client()`), and save.
12. **Step 12 / 13 — Add the structured JSON request to `desk-chat`:** Append lines 37–51 of [`triage_message.py`](triage_message.py) at the end of the file (`model="desk-chat"`, JSON-only instructions, `input=hidden`, `temperature=0`, `max_output_tokens=300`, `json.loads(response.output_text)`, and the `Sentiment:` / `Summary:` prints), and save.
13. **Step 13 / 13 — Run the full triage app on Hannah's, Inés's, and Dale's messages:**
    ```bash
    python triage_message.py inbox/05-hannah-brooks.txt
    python triage_message.py inbox/02-ines-castillo.txt
    python triage_message.py inbox/03-dale-prescott.txt
    ```

### Expected output (example run)

Azure Language's `Language:` and `Hidden:` lines are deterministic; `desk-chat`'s `Summary:` wording may vary slightly between runs.

```text
Language:  English
Hidden:    Hi, I am writing about my navy backpack from flight 274, tag
JA 8700, report R-1004. When you find it, please deliver it to my home
address: ************************. You can call me on ************** or
write to *************************. In case you need it for the claim,
my passport number is K*******. *************
Sentiment: neutral
Summary:   Passenger reports lost navy backpack from flight 274 and
provides contact details.
```

---

## When a step fails (troubleshooting)

Read the **last line** of the error first — it names the step that broke:

| Last error line | What went wrong | How to fix it |
|---|---|---|
| `KeyError: 'RESOURCE_ENDPOINT'` (or `'PROJECT_ENDPOINT'`) | The environment variable is missing or misspelled in `.env`. | Check **Step 03** (or Lesson 04-06's project endpoint step), make sure `.env` is saved in `juniper-desk`, and verify there are no extra spaces around `=`. |
| Message mentions `az login` or `ClientAuthenticationError` / expired token | Your Azure CLI sign-in expired or the terminal cannot find `az`. | Run `az login` in the terminal (as in Lesson 04-06) and re-run `triage_message.py`. |
| `ModuleNotFoundError: No module named 'azure.ai.textanalytics'` | Azure Language's library is not installed in the active Python environment. | Make sure `(.venv)` is active and re-run **Step 04** (`pip install azure-ai-textanalytics`). |
| `HttpResponseError` with `401` / `403` / `PermissionDenied` from Azure Language | The signed-in account lacks a data-plane role on the Foundry resource. | Confirm you signed in with the account that owns the resource (which holds the **Azure AI User** / **Cognitive Services User** role on the Foundry resource), or ask the resource owner to assign that role. |
| `json.decoder.JSONDecodeError` | `desk-chat` returned text that was not plain JSON (for example extra prose or formatting). | Run the command once more and verify lines 39–44 of `triage_message.py` still instruct `"Answer with JSON only:"`. |

---

## Decision practice question (AI-901)

**Scenario:** Alex's triage app sends every message to Azure Language for its language and personal details, and to `desk-chat` for a summary. Rosa asks what the code needs to reach both.

**Question:** What does the code need?

- **A.** One client object, made with the project's endpoint: Foundry passes each request on to the right service.
- **B.** Two client objects, each made with its own service's endpoint and a credential: a key or a sign-in.
- **C.** One client object, made with the resource's key: the key opens every service of the resource.
- **D.** Two client objects, both given the deployment name `desk-chat`, so Azure knows where to send each request.

### Answer: **B**

- **Why B is right:** Each service answers at its own address through its own client library (`TextAnalyticsClient` at `RESOURCE_ENDPOINT` for Azure Language, and `AIProjectClient` / `get_openai_client()` at `PROJECT_ENDPOINT` for `desk-chat`). Both clients accept either an API key or a shared Entra ID sign-in (`DefaultAzureCredential`).
- **Why A is wrong:** One project endpoint feels tidy, but `AIProjectClient.get_openai_client()` only hands back a client for your project's models. It has no method for Azure Language's language detection or PII redaction.
- **Why C is wrong:** An API key only proves a request is yours — it is neither an address nor a client. Even when one key works for both services on the same Foundry resource, one client object still cannot perform both services' jobs.
- **Why D is wrong:** A deployment name (`desk-chat`) selects your deployed chat model inside the model service. Azure Language has no deployment of yours; it runs fixed jobs at the resource's own address.
