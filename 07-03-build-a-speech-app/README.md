# Lesson 07-03: Build a speech app — a voicemail in, a spoken answer out

This folder contains the two finished Python speech files, the three sample traveler voicemails, the package list, and the environment variable template for Lesson 07-03 of **Microsoft AI-901: Azure AI Fundamentals**.

> **Sign-in note:** Both `voicemail_to_text.py` and `speak_update.py` reuse your existing Azure CLI sign-in from Lesson 04-06 (`az login`) through `DefaultAzureCredential` and your Foundry resource's own address (`RESOURCE_ENDPOINT`) from Lesson 06-04. They read **no API key**. Microsoft's own Speech SDK examples also accept an API key in the same `SpeechConfig` spot (`subscription=...`); either authentication option works with this library. Keep your `.env` file private and never share it or open it on screen.

## Files in this kit

- [`voicemail_to_text.py`](voicemail_to_text.py) — the complete 44-line speech recognition script as it ends the lesson (including the phrase list and `phrases.setWeight(2.0)` on lines 21–23).
- [`speak_update.py`](speak_update.py) — the complete 28-line speech synthesis script that saves `update-dale.wav` in Ava's neural voice.
- [`requirements.txt`](requirements.txt) — the Python libraries used by both files (`azure-cognitiveservices-speech==1.53.1` added alongside `azure-identity` and `python-dotenv`).
- [`.env.example`](.env.example) — template showing the one environment variable both files read (`RESOURCE_ENDPOINT`, already added in Lesson 06-04).
- `media/` — three sample traveler voicemails (`voicemail-sam.wav`, `voicemail-dale.wav`, `voicemail-ines.wav`). Every caller, flight, bag tag, and detail in `media/` is made up for this course.

---

## Follow-along steps (Steps 01–12)

Run every command inside your `juniper-desk` folder with your Python virtual environment `(.venv)` active and your Azure CLI session signed in (`az login`). Every step works the same way on Windows, macOS, and Linux.

1. **Step 01 / 12 — Copy `media/` into `juniper-desk`:** Copy the `media/` folder (`voicemail-dale.wav`, `voicemail-ines.wav`, `voicemail-sam.wav`) from this kit into your `juniper-desk` folder. Confirm `RESOURCE_ENDPOINT` is already in your `.env` file from Lesson 06-04 — no change to `.env` is needed today.
2. **Step 02 / 12 — Install Azure Speech's Python SDK (`(.venv)` on):**
   ```bash
   pip install azure-cognitiveservices-speech
   ```
   Wait for the final line confirming `Successfully installed azure-cognitiveservices-speech-...`.
3. **Step 03 / 12 — Create `voicemail_to_text.py` (Part 1, lines 1–19):** Create a new file named `voicemail_to_text.py` in `juniper-desk`, paste lines 1–19 from [`voicemail_to_text.py`](voicemail_to_text.py) (imports, `load_dotenv()`, `SpeechConfig` with `RESOURCE_ENDPOINT` and `DefaultAzureCredential()`, `speech_recognition_language = "en-US"`, `AudioConfig(filename=sys.argv[1])`, and `SpeechRecognizer`), and save.
4. **Step 04 / 12 — Add the sentence and stop handlers (Part 2, lines 25–44):** At the bottom of `voicemail_to_text.py`, add a blank line followed by lines 25–44 from [`voicemail_to_text.py`](voicemail_to_text.py) (`finished = threading.Event()`, `heard(event)`, `stopped(event)`, event connections, `start_continuous_recognition()`, `finished.wait()`, and `stop_continuous_recognition()`), and save.
5. **Step 05 / 12 — Run on Sam's voicemail:**
   ```bash
   python voicemail_to_text.py media/voicemail-sam.wav
   ```
   Watch Sam's transcript print in the terminal with bag tag `JA 4829` intact.
6. **Step 06 / 12 — Run on Dale's voicemail (before the phrase list):**
   ```bash
   python voicemail_to_text.py media/voicemail-dale.wav
   ```
   Compare the printed transcript with what Dale says in `media/voicemail-dale.wav`. Over the loud gate background, the recognizer drops a letter in the tag (`J2340`), writes `"Yeah"` as `"Jeff"`, and writes `"at my hotel"` as `"in my hotel"`.
7. **Step 07 / 12 — Add the expected phrase list and weight (Part 3, lines 21–23):** Right underneath the `recognizer = speechsdk.SpeechRecognizer(...)` block (between line 19 and `finished = threading.Event()`), insert lines 21–23 from [`voicemail_to_text.py`](voicemail_to_text.py) — including `phrases.setWeight(2.0)` — and a blank line after them, then save:
   ```python
   phrases = speechsdk.PhraseListGrammar.from_recognizer(recognizer)
   phrases.addPhrase("JA 2340")  # a tag the desk expects to hear
   phrases.setWeight(2.0)  # weigh the hint strongly for noisy audio
   ```
8. **Step 08 / 12 — Run Dale's voicemail again:**
   ```bash
   python voicemail_to_text.py media/voicemail-dale.wav
   ```
   Confirm that the bag tag now returns accurately as `JA 2340`, while `"Jeff"` and `"in my hotel"` remain unchanged because the phrase list boosted only the expected tag.
9. **Step 09 / 12 — Create `speak_update.py` (Part 1, lines 1–16):** Create a new file named `speak_update.py` in `juniper-desk`, paste lines 1–16 from [`speak_update.py`](speak_update.py) (the same `RESOURCE_ENDPOINT` and `DefaultAzureCredential()`, `speech_synthesis_voice_name = "en-US-Ava:DragonHDLatestNeural"`, `AudioOutputConfig(filename="update-dale.wav")`, and `SpeechSynthesizer`), and save.
10. **Step 10 / 12 — Add the update text and synthesis call (Part 2, lines 17–28):** Append lines 17–28 from [`speak_update.py`](speak_update.py) (`update`, `speak_text_async(update).get()`, duration check, confirmation print, and `Error:` branch), and save.
11. **Step 11 / 12 — Run `speak_update.py`:**
    ```bash
    python speak_update.py
    ```
    After a few seconds, the terminal prints `Saved update-dale.wav (13.4 seconds of speech)` (the exact duration may vary slightly).
12. **Step 12 / 12 — Play `update-dale.wav`:** Open `update-dale.wav` in Visual Studio Code's audio preview (or your computer's audio player) and press **Play** to hear Ava read the desk's update with tag `JA 2340`.

---

### Expected output (example runs)

Azure Speech's exact wording and punctuation can vary slightly between runs.

**Sam's voicemail (`media/voicemail-sam.wav`):**
```text
Listening to media/voicemail-sam.wav
Hi, this is Sam Whitaker. My bag didn't arrive on Flight 417 on Friday
evening. The tag number is JA 4829. It's a Navy hard shell suitcase with
a yellow ribbon on the handle. My report number is R 1001. Could you
call me back on 555-0147? Thanks a lot. Bye.
```

**Dale's voicemail before phrase list (`media/voicemail-dale.wav`):**
```text
Listening to media/voicemail-dale.wav
Jeff, this is Dale Prescott again. Flight 417, my golf bag tag J2340.
I've got a tee time on Sunday at 9 and nobody calls me back. I want
those clubs in my hotel by Saturday night. Call me today.
```

**Dale's voicemail after adding `phrases.addPhrase("JA 2340")` and `phrases.setWeight(2.0)`:**
```text
Listening to media/voicemail-dale.wav
Jeff, this is Dale Prescott again. Flight 417, my golf bag tag JA 2340.
I've got a tee time on Sunday at 9 and nobody calls me back. I want
those clubs in my hotel by Saturday night. Call me today.
```

**Synthesizing the desk's reply (`speak_update.py`):**
```text
Saved update-dale.wav (13.4 seconds of speech)
```

---

## Your own try: Inés Castillo's Spanish voicemail

`media/voicemail-ines.wav` is a voicemail recorded in Spanish.

1. Open `voicemail_to_text.py` and change line 14 from `"en-US"` to `"es-MX"`:
   ```python
   speech_config.speech_recognition_language = "es-MX"
   ```
2. Save the file and run:
   ```bash
   python voicemail_to_text.py media/voicemail-ines.wav
   ```
3. Confirm her words come back in Spanish with her bag tag (`JA 3810`) intact for the Spanish-speaking colleague on the desk.
4. Change line 14 back to `"en-US"` and save when you finish.

---

## When a step fails (troubleshooting)

Whenever a speech call fails, read the message printed right after **`Error:`** (line 35 of `voicemail_to_text.py` or line 28 of `speak_update.py`) — it names the exact step that stopped:

| Error message / symptom | What went wrong | How to fix it |
|---|---|---|
| Message mentions `az login`, expired token, or `CredentialUnavailableError` | Your Azure CLI sign-in expired or `az` is not signed in. | Run `az login` in your terminal (as in Lesson 04-06) and re-run the script. |
| `401`, `403`, or `Authentication` / permission error after `Error:` | Your signed-in account lacks a Speech data-plane role on the Foundry resource. | Confirm you signed in with the resource owner's account, or ask the owner to assign **Cognitive Services Speech User** (or **Azure AI User**) on the Foundry resource. |
| `KeyError: 'RESOURCE_ENDPOINT'` | `RESOURCE_ENDPOINT` is missing or misspelled in `.env`. | Check Lesson 06-04 Step 03 and `.env.example`; confirm `.env` is saved in `juniper-desk` with no spaces around `=`. |
| `ModuleNotFoundError: No module named 'azure.cognitiveservices'` | The Speech SDK is not installed in the active Python environment. | Activate `(.venv)` and run **Step 02** (`pip install azure-cognitiveservices-speech`). |
| Linux error mentioning `libasound` or `libssl` | The Speech SDK native runtime needs system audio/SSL libraries. | On Ubuntu/Debian, install them with `sudo apt-get update && sudo apt-get install -y libasound2t64 libssl3` (or `libasound2` on older releases). |
| Script prints `Listening to ...` and then nothing | The audio file path is wrong or the file is not a standard PCM WAV file. | Check the path after `python voicemail_to_text.py` (for example `media/voicemail-sam.wav`) and verify the file exists inside `juniper-desk/media/`. |

---

## Decision practice question (AI-901)

**Scenario:** Rosa wants every voicemail left overnight written down by a small app. Each voicemail is a saved sound file.

**Question:** What does the app set up to print what each caller said?

- **A.** A synthesizer, with an audio output setting that names the voicemail file.
- **B.** A recognizer, with an audio setting that names the voicemail file.
- **C.** A recognizer, with the computer's microphone as its audio setting.
- **D.** A recognizer, with the voice's name set to the caller's voice.

### Answer: **B**

- **Why B is right:** A `SpeechRecognizer` sends audio to Azure Speech and gets text back, and `AudioConfig(filename=...)` points it at each saved voicemail file (as on line 15 of `voicemail_to_text.py`).
- **Why A is wrong:** A synthesizer goes in the opposite direction — text in and audio out — and its audio output setting names a destination file to write speech into, not a voicemail to transcribe.
- **Why C is wrong:** A recognizer is the right object, but using the computer's microphone listens live to someone speaking at the machine rather than reading saved overnight voicemail files.
- **Why D is wrong:** A voice name (`speech_synthesis_voice_name`) belongs to speech synthesis to choose which voice speaks the output; a recognizer sets the listening language (`speech_recognition_language`, as on line 14).
