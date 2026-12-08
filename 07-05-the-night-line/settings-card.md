# The night line: settings card

A voice agent (`night-line`) in Microsoft Foundry, set up for overnight baggage desk callers. Interaction mode **Voice** is chosen when the agent is created and cannot be changed later.

| Setting | What it controls | The night line (Version 5) |
|---|---|---|
| Instructions | What the agent says and its limits, sent ahead of every turn | Written for the ear: one or two short sentences, one question at a time, tag and flight numbers spoken one character at a time, never approve/promise/refuse a payment (see `night-line-instructions.md`) |
| Greeting | What the agent says when a voice session starts | **Fixed message:** `"Juniper Air's night baggage line. I'm an automated assistant. How can I help with your bag?"` |
| Voice | How the answers sound | **Ava** (`Ava Dragon HD Latest`), at normal speed. Voice changes how answers sound, not how long they are — short answers come from Instructions |
| Knowledge | Where policy rules come from | Existing baggage policy knowledge base, `baggage-policy-kb` |
| Automatic turn detection (Advanced settings) | When the caller has finished speaking | **Azure semantic:** judges by the meaning of what was said, so `"the tag number is, um..."` stays open. **Basic** counts silence (for example, `0.5` s / `500 ms` ends the turn) |
| Interim response (Advanced settings -> Conversational behavior) | A short line spoken while the agent works on an answer | **On**, **Static messages** (e.g., `"One moment, I'm checking the policy."`), **Response threshold** `500 ms`. Signals "I'm working on it", never "it's done" |
| Other Advanced settings | How the agent hears (User transcript model, Language, Phrase list, Noise suppression, Echo cancellation) | Left at defaults |

## When a call goes wrong
- **The agent answers before the caller finishes:** Check **Turn detection** — use **Azure semantic**, or increase the silence duration if using **Basic**.
- **Dead air while the agent looks something up:** Turn on **Interim response** and set a short response threshold (such as `500 ms`).
- **Answers are too long to follow by ear:** Edit **Instructions** (Tone section), not the Voice setting.
- **The agent stops hearing you after a few seconds:** In your browser's site settings for Microsoft Foundry, pick your microphone by its exact device name instead of `"Default"`.
- **Your first words vanish:** Wait until the fixed greeting finishes before speaking.
- **A word comes out wrong in the transcript:** Read what speech recognition heard in the transcript, and add a **Phrase list** for names, airlines, or tag codes.

It costs nothing while nobody calls — there is no model deployment to keep running and no hourly charge.
