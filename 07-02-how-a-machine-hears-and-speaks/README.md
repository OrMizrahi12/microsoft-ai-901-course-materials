# Lesson 07-02: How a Machine Hears, and How It Speaks

This folder holds the learner resources for Lesson 07-02 of the Microsoft AI-901 (Azure AI Fundamentals) course.

## Files in this folder

- `hearing-and-speaking-diagram.png` — Side-by-side reference picture of **Inside a model** for hearing (speech recognition) and speaking (speech synthesis), with the trace of Sam Whitaker's first five words underneath.
- `voicemail-dale.wav` — Dale Prescott's lost-luggage voicemail recorded from a noisy boarding gate (`Flight 417`, bag tag `JA 2340`, report `R-1003`).
- `desk-reply-dale.txt` — The baggage desk's written reply confirming Dale's report `R-1003`, bag tag `JA 2340`, a callback today, and the closing line `"We're looking for your golf bag."`.

## Follow along in Microsoft Foundry

Both playgrounds run directly on your existing Foundry resource (`Build > Services > Speech`) with no separate Speech resource required.

### Step 1 — Test a noisy voicemail in Speech to Text
1. Open **Build > Services > Speech > Speech to Text** in Microsoft Foundry (`ai.azure.com`).
2. Keep **Speech Service** on **Real-time transcription**, **Model** on **Azure Speech (Default)**, and **Language** on **English (United States)**.
3. Upload `voicemail-dale.wav` and watch the transcript stream across the box.
4. Click **Play** on the audio player to listen while reading the transcript: notice where background noise caused the recognizer to write a likely-sounding word (`Jeff`, `J2340`, `in my hotel`) with no gap and no warning mark.
5. Under **Parameters**, locate **Language** (`English (United States)`) and **Language identification** right underneath (used when callers speak different languages and the desk cannot know the language in advance).

### Step 2 — Hear prosody change on one punctuation mark
1. Open **Build > Services > Speech > Text to Speech** and switch to the **Playground** tab.
2. Clear the sample text, paste the contents of `desk-reply-dale.txt`, confirm **Ava** is selected as the voice, and click **Play**.
3. Clear the text box and type only the last line: `We're looking for your golf bag.` Click **Play** and listen to the falling pitch at the end.
4. Delete only the period and type a question mark: `We're looking for your golf bag?` Click **Play** again — the exact same words and phonemes now climb sharply at the end.

## Key terms from this lesson

| Term | Meaning |
|---|---|
| **Phoneme** | One of the small individual sounds that spoken words are made of (about 44 in English). |
| **Acoustic model** | The model that matches short slices of sound to phonemes. |
| **MFCC** | A short list of numbers (typically 13) that describes the ear-relevant shape of one 25 ms slice of sound while dropping volume. |
| **Prosody** | The rhythm and melody of speech — pitch, pauses, and stress. |

## Practice question

Inés Castillo leaves her voicemail in Spanish. The desk's recognizer is set to English, so her words come out wrong. What should the desk change?

- **A.** Set the recognizer's language to Spanish
- **B.** Turn her recording up louder
- **C.** Pick a Spanish voice for the desk's reply
- **D.** Nothing — the language model will find English words for her

<details>
<summary>Show answer</summary>

**A. Set the recognizer's language to Spanish.** Both the phonemes an acoustic model knows and the words a language model ranks belong to one language, so both models must match the language the caller speaks.

- **B** fails because MFCC numbers keep the shape of a sound and drop how loud the recording was.
- **C** changes the speaking side (Text to Speech), not how her voicemail is heard (Speech to Text).
- **D** fails because an English language model picks likely English words for the sounds it receives — it does not translate.

</details>

*(All traveler names, bag tags, report numbers, and sample recordings in this folder are made up for this course.)*
