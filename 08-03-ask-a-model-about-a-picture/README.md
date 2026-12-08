# Lesson 08-03: Ask a model about a picture, in the playground and in code

This folder contains the finished Python vision script, Tom's 5-line warehouse instructions, the four travelers' bag photos, the package list, and the environment variable template for Lesson 08-03 of **Microsoft AI-901: Azure AI Fundamentals**.

> **Sign-in note:** `describe_bag_photo.py` reuses your existing Azure CLI sign-in from Lesson 04-06 (`az login`) through `DefaultAzureCredential` and your Foundry project endpoint (`PROJECT_ENDPOINT`) from `.env`. It reads **no API key**. Keep your `.env` file private and never share it or open it on screen.

## Files in this kit

- [`describe_bag_photo.py`](describe_bag_photo.py) — the complete 34-line Python script as it ends the lesson (opens a local photo, writes it out as Base64 text, sends it next to the question `"Describe this bag."` to `desk-chat`, and prints the short description plus input tokens).
- [`shelf-prompt.txt`](shelf-prompt.txt) — the exact 5-line system instructions for `desk-chat` (pasted into the playground in Step 02 and read from disk on line 22 of `describe_bag_photo.py`), including the fifth line `"If there is no photo, say so."`.
- [`requirements.txt`](requirements.txt) — the Python libraries used by the script (`azure-ai-projects`, `azure-identity`, `openai`, `python-dotenv`, already installed in `.venv` from Module 4).
- [`.env.example`](.env.example) — template showing the one environment variable `describe_bag_photo.py` reads (`PROJECT_ENDPOINT`, already set in Lesson 04-06).
- `media/` — four sample travelers' bag photos (`bag-sam.jpg`, `bag-golf.jpg`, `bag-backpack.jpg`, `bag-red-soft.jpg`). Every traveler, flight, and bag in `media/` is made up for this course.

---

## Follow-along steps (Steps 01–10)

Run every command inside your `juniper-desk` folder with your Python virtual environment `(.venv)` active and your Azure CLI session signed in (`az login`). Every step works the same way on Windows, macOS, and Linux.

1. **Step 01 / 10 — Copy photos & `shelf-prompt.txt`:** Copy the four bag photos (`bag-backpack.jpg`, `bag-golf.jpg`, `bag-red-soft.jpg`, `bag-sam.jpg`) from `media/` into `juniper-desk/media/`, and copy `shelf-prompt.txt` into `juniper-desk/`.
2. **Step 02 / 10 — Paste `shelf-prompt.txt` into Instructions:** Open `desk-chat`'s chat playground in your Foundry project (`juniper-desk`), start a new chat with no tools, select the default text in the **Instructions** box, and paste the five lines from [`shelf-prompt.txt`](shelf-prompt.txt).
3. **Step 03 / 10 — Send the question with no photo:** Type `Describe this bag.` into the message box without attaching a file and send it. Confirm `desk-chat` answers that no photo was provided (`There is no photo provided.`).
4. **Step 04 / 10 — Attach `media/bag-sam.jpg` and ask:** Start a new chat (or stay in the playground with the same Instructions), click the paperclip icon, select `media/bag-sam.jpg`, type `Describe this bag.`, and send it. Read the eight short lines describing Sam's suitcase.
5. **Step 05 / 10 — Create `describe_bag_photo.py` (Part 1, lines 1–18):** In Visual Studio Code, create a new file named `describe_bag_photo.py` inside `juniper-desk/`, paste lines 1–18 from [`describe_bag_photo.py`](describe_bag_photo.py) (imports, signed-in Foundry client, opening `sys.argv[1]`, Base64 text conversion, and printing the path and character length), and save.
6. **Step 06 / 10 — Run Part 1 on Sam's bag photo:**
   ```bash
   python describe_bag_photo.py media/bag-sam.jpg
   ```
   Confirm the terminal prints `Photo: media/bag-sam.jpg` and `As text: 365824 characters, starting /9j/4AAQSkZJRgABAQAAAQAB` immediately, with no request sent to Azure yet.
7. **Step 07 / 10 — Paste lines 19–34 and save (Part 2):** Jump to the end of `describe_bag_photo.py` (`Ctrl+End`), add a blank line followed by lines 20–34 from [`describe_bag_photo.py`](describe_bag_photo.py) (the `client.responses.create(...)` call carrying both `input_text` and `input_image` parts, plus printing `response.output_text` and `response.usage.input_tokens`), and save.
8. **Step 08 / 10 — Run the full app on Sam's bag photo:**
   ```bash
   python describe_bag_photo.py media/bag-sam.jpg
   ```
   After a few seconds, confirm `desk-chat` prints short shelf clues about Sam's suitcase and a final line counting about 1,477 input tokens (`Tokens in the request: 1477`).
9. **Step 09 / 10 — Run on Dale's golf bag and Hannah's backpack:**
   ```bash
   python describe_bag_photo.py media/bag-golf.jpg
   python describe_bag_photo.py media/bag-backpack.jpg
   ```
   Compare Hannah's dark blue backpack against Sam's dark blue suitcase: colour alone would send Tom to two shelves, while bag type and marks separate them immediately.
10. **Step 10 / 10 — Check the words against the photo:** Open `media/bag-sam.jpg` in Visual Studio Code and verify each described mark (yellow ribbon on the top handle, green circular tree sticker, scuff marks on the lower right corner, four black wheels) against the photo. Keep in mind that size (`medium size`) is an estimate with nothing beside the bag for scale.

---

### Expected output (example runs)

Model wording and phrasing can vary slightly between runs even at `temperature=0`.

**Part 1 (`describe_bag_photo.py` lines 1–18):**
```text
Photo: media/bag-sam.jpg
As text: 365824 characters, starting /9j/4AAQSkZJRgABAQAAAQAB
```

**Part 2 (`python describe_bag_photo.py media/bag-sam.jpg`):**
```text
Photo: media/bag-sam.jpg
As text: 365824 characters, starting /9j/4AAQSkZJRgABAQAAAQAB
Hard-shell suitcase, dark blue, medium size
Four black wheels at the base
Yellow ribbon tied to the top handle
Green circular sticker with white tree symbol on front
Horizontal ridges across the body
Scuff marks on the lower right corner
Black zipper running around the edge
No visible brand or logo
Tokens in the request: 1477
```

---

## Your change

Try the fourth traveler's bag photo (`media/bag-red-soft.jpg`) and narrow the question:

1. Run the script as-is on the fourth photo:
   ```bash
   python describe_bag_photo.py media/bag-red-soft.jpg
   ```
2. Open `describe_bag_photo.py` and change the text on line 26 from `"Describe this bag."` to ask **only for the type and the colour** (for example, `"Give only the bag type and colour on one short line."`).
3. Save and run the command again:
   ```bash
   python describe_bag_photo.py media/bag-red-soft.jpg
   ```
   You should get back a single concise line instead of eight lines.
4. Change line 26 back to `"Describe this bag."` and save when you finish.

---

## When a step fails (troubleshooting)

Whenever a run fails, read the **last line of the error** first — it names the step that broke:

| Error message / symptom | What went wrong | How to fix it |
|---|---|---|
| `FileNotFoundError: [Errno 2] No such file or directory: '...'` | The photo path after `python describe_bag_photo.py` is misspelled, or `shelf-prompt.txt` is not in `juniper-desk/`. | Check the exact path (for example `media/bag-sam.jpg`) using `Tab` completion, and confirm `shelf-prompt.txt` sits beside `describe_bag_photo.py`. |
| `400` / invalid image format error from Azure | The image file format does not match the `data:image/jpeg;base64,` label on line 27 (for example, you passed a `.png` file). | Update the MIME label on line 27 to match the file format (such as `data:image/png;base64,`). |
| `429` / rate limit (`RateLimitError`) | You hit `desk-chat`'s per-minute token limit (10,000 tokens per minute). | Wait one minute and run the command again. |
| `IndexError: list index out of range` | No photo file path was passed after `python describe_bag_photo.py`. | Include a photo path on the command line: `python describe_bag_photo.py media/bag-sam.jpg`. |
| `KeyError: 'PROJECT_ENDPOINT'` | `PROJECT_ENDPOINT` is missing from `.env`. | Check `.env.example` and Lesson 04-06; save `.env` in `juniper-desk/` with no spaces around `=`. |
| `CredentialUnavailableError` or `401` / `403` | Your Azure CLI sign-in expired or your account lacks access to the Foundry project. | Run `az login` in the terminal and confirm your account has the **Azure AI User** (or **Foundry User**) role on the resource. |

---

## Decision practice question (AI-901)

**Scenario:** Tom keeps the photos of found bags on the warehouse computer. His small app must send each photo to `desk-chat` with the question `"Describe this bag."`

**Question:** How does each request carry its photo?

- **A.** The photo's file name on Tom's computer, as the picture's web address.
- **B.** The photo written out as Base64 text, as a second part of the user's message, next to the question.
- **C.** The photo written out as Base64 text, inside the instructions.
- **D.** The photo sent once in a first request; later requests only ask about it.

### Answer: **B**

- **Why B is right:** The user message holds a list of content parts — a text part (`input_text`) and a picture part (`input_image`) — and the picture part carries the local photo written out as Base64 text (as on lines 26–27 of `describe_bag_photo.py`).
- **Why A is wrong:** A web address in `image_url` must be one Azure can fetch itself (such as a public web page). A local file name points into Tom's computer, on our side of the line where Azure cannot reach.
- **Why C is wrong:** Instructions are plain text for the model to read, so pasting Base64 there delivers hundreds of thousands of raw letters instead of an image. A picture belongs in an `input_image` part.
- **Why D is wrong:** A deployment keeps nothing between separate requests; each request carries everything `desk-chat` receives, so each request must carry its own photo.
