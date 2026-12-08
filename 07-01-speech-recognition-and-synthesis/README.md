# Lesson 07-01: Speech Recognition and Speech Synthesis — What Each One Does

This folder holds the learner resources for Lesson 07-01 of the Microsoft AI-901 (Azure AI Fundamentals) course.

## Files in this folder

- `voicemail-sam.wav` — Sam Whitaker's lost-luggage voicemail (`Flight 417`, bag tag `JA 4829`, report `R 1001`, callback `555-0147`).
- `desk-reply.txt` — The baggage desk's written reply confirming Sam's report, tag, and the $60/day essentials policy (up to five days, with receipts).
- `speech-feature-card.md` and `speech-feature-card.png` — Side-by-side feature card covering speech recognition vs. speech synthesis, the real-time vs. batch transcription decision rule, and choosing a neural voice by name.

## Follow along in Microsoft Foundry

Both playgrounds run directly on your existing Foundry resource (`Build > Services > Speech`) with no separate Speech resource required.

### Step 1 — Allow microphone access in your browser
1. Open **Build > Services > Speech > Speech to Text** in Microsoft Foundry (`ai.azure.com`).
2. Leave **Speech Service** on **Real-time transcription**, **Model** on **Azure Speech (Default)**, and **Language** on **English (United States)**.
3. Click **Start Recording**. The first time the site asks for microphone access, your browser shows a permission prompt: pick your microphone device and choose **Allow while visiting the site**.
   - *Windows and macOS note:* The first time your browser requests the microphone, your operating system may also show a one-time permission dialog asking you to allow microphone access for your browser.
4. Play `voicemail-sam.wav` (or speak into your microphone) and watch the transcript arrive word by word while audio is still playing, then click **Stop**.

### Step 2 — Hear the desk's written reply in two neural voices
1. Go back to **Speech** and open **Text to Speech**, then switch to the **Playground** tab.
2. Clear the default sample text and paste the contents of `desk-reply.txt`.
3. Open **Voice > Browse all voices**, filter to **English (United States)** and **Female**, confirm **Ava** is selected on **Dragon HD Latest**, and click **Play**.
4. Open the voice list again, pick **Emma**, save your choice, and click **Play** to hear the exact same written reply read in a different neural voice.

### Step 3 — Inspect Batch transcription (without starting a job)
1. Return to **Speech to Text** and open the **Speech Service** dropdown.
2. Select **Batch transcription** and notice that **Start Recording** dims out because batch jobs process already-saved audio files rather than a live microphone.
3. Switch **Speech Service** back to **Real-time transcription** without starting a job.

## Azure Speech pricing reference (Sweden Central, checked 2026-12-08)

Pay-as-you-go rates on Microsoft Azure (`swedencentral`):

- **Speech to Text — Real-time (Standard S1):** $1.00 USD / audio hour (billed per second)
- **Speech to Text — Batch (Standard S1):** $0.18 USD / audio hour (Fast Transcription: $0.36 / audio hour)
- **Text to Speech — Standard Neural (S1):** $15.00 USD / 1M characters
- **Text to Speech — Neural HD / Dragon HD:** $22.00 USD / 1M characters

Running the short follow-along exercises above uses under a minute of audio and a few hundred characters (a fraction of a cent).

## Key terms from this lesson

| Term | Meaning |
|---|---|
| **Speech recognition** | Turning spoken audio into written text. |
| **Speech synthesis** | Turning written text into spoken audio. |
| **Azure Speech** | Azure's ready-made service for both speech recognition and speech synthesis. |
| **Real-time transcription** | Writing down speech while the person is still speaking. |
| **Batch transcription** | Writing down many saved audio recordings later, as one job. |
| **Neural voice** | A voice created by a model trained on human recordings so it sounds close to a person. |

## Practice question

Every morning at 8:00 a.m., Rosa wants all the voicemails left overnight written down so the team can search them before the shift starts. Which should the desk use?

- **A.** Real-time transcription
- **B.** Batch transcription
- **C.** Speech synthesis
- **D.** Azure Language

<details>
<summary>Show answer</summary>

**B. Batch transcription.** The recordings are already finished and saved overnight, and the team wants all of them processed together as one job before the shift.

- **A** is for a voice still coming in live (such as a traveler calling the night line at 2:00 a.m.).
- **C** runs in the opposite direction (text in, spoken audio out), while Rosa needs searchable text.
- **D** works on written text (it can pull out tag numbers once the voicemails are text, but it cannot hear audio recordings).

</details>

*(All traveler names, phone numbers, bag tags, report numbers, and sample recordings in this folder are made up for this course.)*
