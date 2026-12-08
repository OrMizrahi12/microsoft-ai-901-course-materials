# Module 7 practice: speech

Four exam-style items on speech. Answer each before you read the explanations.

## 1 · Identify features and capabilities of speech recognition and speech synthesis

Harrow Lane Museum has a written guide for each of its rooms. It wants visitors to hear each guide on their phones, in a voice that sounds natural.

**Which capability turns the written guide into something visitors hear?**

- A. Speech recognition
- B. Speech synthesis with a neural voice
- C. Real-time transcription
- D. Batch transcription

**Answer: B.**

- A is wrong: speech recognition goes the other way, a voice in and text out, the way Dale's voicemail became text.
- B is right: speech synthesis turns written text into spoken audio, and a neural voice is made by a model, so it sounds close to a person, with a person's rhythm and melody, its prosody. The desk's update to Dale came from the same job.
- C is wrong: real-time transcription writes speech down while the person is still speaking. That's a voice in and text out, live.
- D is wrong: batch transcription writes down many recorded files later, as one job. That's a voice in and text out too.

## 2 · Build a lightweight application by using Azure Speech in Foundry Tools

A Pinecrest Transit app sends each rider's voicemail file to Azure Speech. For a long voicemail, it prints the first sentence and stops.

**What should the developer change in the app?**

- A. Keep recognizing to the end of the file, and wait until it ends
- B. Pick a different voice
- C. Set turn detection to wait longer
- D. Move the app to a new Azure resource

**Answer: A.**

- A is right: asked for one result, a recognizer stops after the first sentence it writes down. The desk's app starts continuous recognition to the end of the file, waits for a flag that is set when the file ends (lines 42 and 43 of `voicemail_to_text.py`), and prints each sentence as it arrives.
- B is wrong: the voice is a setting of the speaking side. It changes how an app sounds, not how long it listens.
- C is wrong: turn detection belongs to a voice agent in a live call, where it decides when the caller has finished. This app reads a saved file.
- D is wrong: the resource only decides where the requests go. At a new address the app would still stop after the first sentence.

## 3 · Build a lightweight application by using Azure Speech in Foundry Tools

Brightwater Clinic's app writes down patients' voicemails with Azure Speech. Patients often name the clinic's own medicine, Corvexa, and the text keeps showing it as "Core Vexa".

**What should the developer add to the app?**

- A. A different voice for the clinic's replies
- B. A list of phrases to expect, with Corvexa in it
- C. Batch transcription instead of one file at a time
- D. Louder recordings

**Answer: B.**

- A is wrong: a voice is how the clinic's replies sound. It changes nothing the recognizer hears.
- B is right: a language model picks the words that are most likely for the sounds, and a made-up name is never the likeliest on its own. A list of phrases to expect makes it a likely pick, as the desk's three phrase lines (lines 21 to 23 of `voicemail_to_text.py`) did for Dale's tag, JA 2340.
- C is wrong: batch transcription changes when the files are written down, not which words are likely.
- D is wrong: louder audio gives the acoustic model the same speech sounds, and the language model still picks the likelier, common words.

## 4 · Respond to spoken prompts by using a deployed multimodal model

Larkfield Library's agent answers typed questions from the library's own rules, and its model reads text. The library switches on the agent's voice mode so that people can call it.

**When a caller asks a question, what happens before the agent's model reads it?**

- A. Azure Speech writes the question down as text
- B. The model listens to the sound itself
- C. The call is saved and transcribed in a batch the next morning
- D. An interim response answers it

**Answer: A.**

- A is right: the agent's model reads text, so Voice Live writes each turn down first with speech recognition. The model answers from the rules, speech synthesis reads the answer out, and the transcript keeps both sides in writing. It's the same first job the desk's app did on Dale's voicemail.
- B is wrong: only a model that takes sound in, a multimodal one, listens to the sound itself. This one reads text.
- C is wrong: a caller waits on the line for the answer, so the words are written down while the person speaks, not the next morning.
- D is wrong: an interim response is a short line the agent says while it works, such as "one moment while I check". It means the work is under way, not done.
