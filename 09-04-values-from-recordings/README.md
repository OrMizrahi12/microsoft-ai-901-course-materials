# Lesson 09-04: Values from recordings: the voicemail and a video

This folder contains the runner script, schema files, sample recordings, open reports CSV, and complete follow-along guide for Lesson 09-04 of **Microsoft AI-901: Azure AI Fundamentals**. Every traveler name, voicemail, video clip, and report entry is fictional course data.

## Files in this kit

- [`try_recording.py`](try_recording.py) — Short Python runner that sends an audio or video file to a custom analyzer via `begin_analyze_binary` and prints each field name, value, and confidence score.
- [`schemas/voicemail-schema.json`](schemas/voicemail-schema.json) — Custom audio schema (`baseAnalyzerId: "prebuilt-audio"`) with five fields (`caller`, `tagNumber`, `callbackNumber`, `medicine`, `mood`).
- [`schemas/foundbag-schema.json`](schemas/foundbag-schema.json) — Custom video schema (`baseAnalyzerId: "prebuilt-video"`) with five fields (`bagType`, `color`, `marks`, `tagText`, `shelf`).
- [`media/voicemail-sam.wav`](media/voicemail-sam.wav) — Sam Whitaker's English voicemail (flight `417`, tag `JA 4829`), uploaded to **Audio search** in Step 1.
- [`media/voicemail-ines.wav`](media/voicemail-ines.wav) — Inés Castillo's Spanish voicemail (flight `451`, tag `JA 7352`, insulin in bag, no callback number), analyzed by `juniper_voicemail` in Step 6.
- [`media/video-found-bag.mp4`](media/video-found-bag.mp4) — Tom Okafor's 20-second warehouse clip from shelf `14` (navy hard-shell suitcase, yellow ribbon, scuff, green tree sticker, torn tag `JA4, 29`), analyzed by **Video search** (Step 7) and `juniper_foundbag` (Step 9).
- [`media/open-reports.csv`](media/open-reports.csv) — Juniper Air's 312 open bag reports, searched with regular expression `JA 4.29` in Step 10.

---

## Prerequisites

- Your `juniper-desk` Foundry project with the three Content Understanding model defaults configured (Lesson 09-02).
- `make_analyzer.py` and your `.env` (`RESOURCE_ENDPOINT`) in `~/juniper-desk/` from Lesson 09-03, with your Python virtual environment active and `az login` signed in.
- Copy `media/` into `~/juniper-desk/media/` (or a local lesson folder for browser uploads).

---

## Follow-along steps (Steps 1–10)

1. **Step 1 — Services › Content Understanding › Audio search › Upload `voicemail-sam.wav`:**
   In Microsoft Foundry (`https://ai.azure.com`), open your **`juniper-desk`** project, go to **Build > Services > Document Intelligence and Content Understanding**, expand **Multimodal, RAG and Search**, and open **Audio search**. Click **Browse for files**, select [`media/voicemail-sam.wav`](media/voicemail-sam.wav), and press **Play** to hear Sam's first three sentences, pausing right after his tag number (`JA 4829`).
2. **Step 2 — Run analysis › transcript and summary:**
   Click **Run** (analysis takes about 17 seconds). Under **Content**, inspect the full timestamped WEBVTT transcript (including `The tag number is JA4829.`). Under **Fields**, read the two-sentence abstractive **Summary** (`JA 4829 · R-1001 · 555-0147`). Notice there are no separate table columns yet.
3. **Step 3 — Save `schemas/voicemail-schema.json`:**
   In Visual Studio Code inside `~/juniper-desk`, create `schemas/voicemail-schema.json` and paste [`schemas/voicemail-schema.json`](schemas/voicemail-schema.json). It uses `baseAnalyzerId: "prebuilt-audio"`, `gpt-4.1`, and five fields (`caller`, `tagNumber`, `callbackNumber`, `medicine`, `mood`). Every field uses `generate` (or `classify` for `mood`) because a recording has no printed bounding box on a page—using `extract` on audio is refused.
4. **Step 4 — Build `juniper_voicemail`:**
   In your terminal inside `~/juniper-desk` (with `.venv` active), run:
   ```bash
   python make_analyzer.py juniper_voicemail schemas/voicemail-schema.json
   ```
   Use an underscore in the analyzer name (a dash is refused). After about 8 seconds, `Ready: juniper_voicemail` prints with all five fields.
5. **Step 5 — Paste `try_recording.py` › open `voicemail-ines.wav`:**
   Create `try_recording.py` in `~/juniper-desk` and paste [`try_recording.py`](try_recording.py). Next, open `media/voicemail-ines.wav` in Visual Studio Code's built-in audio player and listen to Inés Castillo's full Spanish voicemail.
6. **Step 6 — Run `juniper_voicemail` › Fields:**
   In your terminal, run:
   ```bash
   python try_recording.py juniper_voicemail media/voicemail-ines.wav
   ```
   After about 22 seconds, inspect the five English values returned from her Spanish call (`Inés Castillo`, `JA 7352`, `(empty)`, `True`, `worried`) and notice the right column: **`no score`** on every single row.
7. **Step 7 — Video search › upload `video-found-bag.mp4` › Run analysis:**
   Return to Foundry's **Multimodal, RAG and Search** list, open **Video search**, upload [`media/video-found-bag.mp4`](media/video-found-bag.mp4), and press **Play** to watch and hear Tom's full clip. Then click **Run** (~33 seconds). Inspect the segment (`00:00.840 => 00:18.440`), the **Summary** under **Fields**, and scroll the WEBVTT transcript box down: the first line starts at `00:03.550` (`Navy hardshell suitcase...`), missing Tom's opening sentence (`Found bag, shelf fourteen.`).
8. **Step 8 — Save `schemas/foundbag-schema.json` › build `juniper_foundbag`:**
   In Visual Studio Code, create `schemas/foundbag-schema.json` and paste [`schemas/foundbag-schema.json`](schemas/foundbag-schema.json) (`baseAnalyzerId: "prebuilt-video"`, five `generate` fields: `bagType`, `color`, `marks`, `tagText`, `shelf`). Then in the terminal, run:
   ```bash
   python make_analyzer.py juniper_foundbag schemas/foundbag-schema.json
   ```
   After about 13 seconds, `Ready: juniper_foundbag` prints with all five fields.
9. **Step 9 — Run `juniper_foundbag` › Fields:**
   In your terminal, run:
   ```bash
   python try_recording.py juniper_foundbag media/video-found-bag.mp4
   ```
   After about 38 seconds, inspect the five structured values returned for the whole clip—including `shelf` `14` (even though the prebuilt transcript missed Tom's first sentence) and `tagText` `JA4, 29 (tag is torn)`—all with **`no score`**.
10. **Step 10 — `open-reports.csv` › Find › `JA 4.29` (regex):**
    Open `media/open-reports.csv` in Visual Studio Code, press `Ctrl+F`, enable the **Use Regular Expression** switch (`Alt+R`, `.*`), type `JA 4.29`, and press `Enter`. The search bar shows **`1 of 1`**, highlighting **`R-1001`** (`flight 417`, navy hard-shell suitcase with a yellow ribbon on the handle, `JA 4829`)—a lead for Rosa's team to verify and confirm with Sam, never an automatic decision.

---

## Reference results: what comes back from each recording run

| Reader · input | What comes back | Confidence score |
|---|---|---|
| Speech page (07-01) · `voicemail-sam.wav` | Spoken words only | `no score` |
| Audio search (prebuilt) · `voicemail-sam.wav` | Timestamped transcript + 2-sentence summary | `no score` |
| `juniper_voicemail` (custom) · `voicemail-ines.wav` | `Inés Castillo` · `JA 7352` · `(empty)` · `True` · `worried` | `no score` |
| Video search (prebuilt) · `video-found-bag.mp4` | `00:00.840–00:18.440` summary + transcript + 19 key frames | `no score` |
| `juniper_foundbag` (custom) · `video-found-bag.mp4` | `suitcase` · `navy` · `yellow ribbon, scuff, green tree sticker` · `JA4, 29` · `14` | `no score` |

> **Remember:** Without a confidence score, check any value you act on against your own records.

---

## If a step fails (troubleshooting)

| Symptom / message | What went wrong | How to fix it |
|---|---|---|
| **Analyzer creation fails with invalid name** | Custom analyzer names cannot contain hyphens (`-`). | Use underscores only (`juniper_voicemail`, `juniper_foundbag`). |
| **Schema rejected with `extract` method error** | `extract` requires printed coordinates on a page, which audio and video do not have. | Use `"method": "generate"` (or `"classify"` for fixed enum lists) in audio and video schemas. |
| **Custom analyzers do not appear in Foundry's web list** | Foundry's Content Understanding web catalog lists Microsoft's prebuilt analyzers only. | Run custom analyzers from the terminal with [`try_recording.py`](try_recording.py). |
| **Prebuilt video transcript drops the first seconds** | Automated speech segmentation can skip brief opening words. | Replay the opening against the first transcript line, and define a dedicated custom field (such as `shelf`) for any critical value. |
| **Rate limit (`429`) during video analysis** | Video extraction consumes more completion tokens than a single page. | Confirm your `desk-fields` (`gpt-4.1`) deployment in Foundry is set to at least **100K TPM** (Global Standard). |

---

## Decision practice question (AI-901)

**Scenario:** Every morning, Rosa wants each overnight voicemail turned into one row of the open reports file. Each row needs the caller, the tag number, the callback number, and whether medicine is in the bag.

**Question:** Which option should the desk use?

- **A.** Batch transcription in Azure Speech
- **B.** The prebuilt audio analyzer in Azure Content Understanding
- **C.** A custom analyzer with a schema of those four fields
- **D.** `desk-chat`, with someone pasting each transcript into the playground

### Answer: **C**

- **Why C is right:** A custom analyzer returns every voicemail directly as the four named columns Rosa's file expects (though the team still checks each tag against open reports because recording values return with no confidence score).
- **Why A is wrong:** Batch transcription transcribes many files as one job, but produces words only—someone still has to read every transcript by hand.
- **Why B is wrong:** The prebuilt audio analyzer adds a summary paragraph, not separate structured columns.
- **Why D is wrong:** A chat model varies its wording from run to run and requires manual pasting.
- **Where the rule flips:** If Rosa only wants overnight voicemails searchable by words by 8:00 a.m., **batch transcription in Azure Speech (A)** is enough.

**Rule to keep:** If the desk needs named values from a recording, give it a schema, because a transcript is only words.
