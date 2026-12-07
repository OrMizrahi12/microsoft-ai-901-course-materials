# Four Text Analysis Techniques — Technique Card

One traveler message (`sam-message.txt`) can feed four different jobs at Juniper Air's baggage desk. Pick the technique by **what the desk needs back**.

## The four techniques on Sam's message

| Technique | What comes back | On Sam's message | What the desk does with it |
|---|---|---|---|
| **Key phrase extraction** | A list of the words or phrases that carry the main points | `Bag did not arrive on flight 417 on Friday evening` · `Bag tag: JA 4829` · `Report number: R-1001` · `Navy hard-shell suitcase with yellow ribbon on handle` · `Scuff on front corner` · `Round green pine tree sticker` · `Staying in the city until Thursday` · `Only the clothes traveled in` · `Requesting location of bag` · `Requesting advice on what to buy until bag arrives` | Tom searches the warehouse shelves for the yellow ribbon and pine tree sticker without reading the whole paragraph. |
| **Entity detection** | Named things (people, places, organizations, dates, numbers), each with its type | `Sam Whitaker (Name)` · `Flight 417 (Flight number)` · `Friday evening (Date/time)` · `JA 4829 (Bag tag number)` · `R-1001 (Report number)` · `Thursday (Date)` | The team drops typed values straight into report boxes and flags deadlines automatically. Notice **yellow ribbon** is not on this list, while **Thursday** is. |
| **Sentiment analysis** | One label for how the writer sounds (`Positive`, `Negative`, `Neutral`, or `Mixed`) | `Negative. The traveler is reporting a missing bag and expressing inconvenience due to only having the clothes they traveled in.` | A queue can be grouped by tone at a glance (while remembering not to let angry tone bury calm, urgent messages). |
| **Summarization** | A shorter version of the text that keeps its main points | `Traveler Sam Whitaker's navy hard-shell suitcase with tag JA 4829 is missing from flight 417, reported under R-1001, and they need information on its location and advice on essentials to buy while staying in the city until Thursday.` | Rosa scans a long message in two seconds and sees every key fact. |

**Rule of thumb:** Pick the technique by **what needs to come back** — searchable points, typed values to fill or sort by, one tone label, or a shorter text to read fast.

## Try all four in your own Microsoft Foundry chat playground

1. Open your `desk-chat` deployment in the Microsoft Foundry chat playground (`ai.azure.com`).
2. Paste `sam-message.txt` into the chat box and send it once under your usual baggage desk instructions so you see a polite traveler reply.
3. Replace the **Instructions** box with the single team rule in `team-instructions.txt`:
   ```text
   You help Juniper Air's baggage desk team read the messages travelers send. Do not reply to the traveler. Keep your answers short.
   ```
4. Keeping the same chat open (so conversation history still carries Sam's message), send each of the four requests from `requests.txt` one at a time:
   1. **Key phrase extraction:** `List the key phrases in that message.`
   2. **Entity detection:** `List the names, places, dates and numbers in that message, with the type of each.`
   3. **Sentiment analysis:** `Is that message positive, negative, neutral or mixed? One word, then one sentence why.`
   4. **Summarization:** `Summarize that message in one sentence.`

> **Note:** Because a chat model writes fresh text each time, your wording and bullet formatting may vary slightly from the table above while pulling the same facts.
