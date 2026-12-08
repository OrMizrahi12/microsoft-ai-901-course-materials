# Feature Card: Azure Speech — Recognition, Synthesis, and Choosing Live vs. Batch

Use this card whenever you need to decide which direction of **Azure Speech** fits a task, whether transcription should run live or later as a batch, and how a spoken voice is selected.

![Two directions, one service](speech-feature-card.png)

## Two directions, one service

| Question | Speech recognition (Speech to Text) | Speech synthesis (Text to Speech) |
|---|---|---|
| **Input** | Spoken audio (microphone, phone line, or saved recording) | Written text |
| **Output** | Searchable written text | Spoken audio in a chosen voice |
| **Desk example** | Sam Whitaker's voicemail (`voicemail-sam.wav`) → text with `Flight 417`, tag `JA 4829`, and report `R 1001` | The desk's written reply (`desk-reply.txt`) → spoken aloud in **Ava** or **Emma** |
| **Where in Foundry** | `Build > Services > Speech > Speech to Text` | `Build > Services > Speech > Text to Speech > Playground` |

## Choosing live now vs. saved for later

| Mode | When to use it | How it runs |
|---|---|---|
| **Real-time transcription** | Someone is speaking live right now (for example, a traveler calling the night line at 2:00 a.m.). | Streams words onto the screen or into your app while the person is still talking. |
| **Batch transcription** | You already have many saved audio recordings waiting to be written down (for example, Rosa's morning pile of overnight voicemails at 8:00 a.m.). | Point Azure at your saved audio files and queue one job; results usually return within minutes with no promised start time. |

> **Decision rule:** Pick **real-time transcription** when a person is still talking live. Pick **batch transcription** when recordings are already saved and you want many files processed together later as one job.

## Picking a voice by name

Every voice in Azure Speech's voice picker is a **neural voice** created by a model trained on human recordings so it sounds close to a person. You change the sound of the exact same written reply simply by picking another voice by name (for example, switching from **Ava** to **Emma**).

*(All traveler names, flight numbers, tag numbers, report numbers, and sample recordings in this course are made up for Juniper Air's baggage desk case.)*
