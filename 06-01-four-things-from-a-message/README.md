# 06-01 Four things to pull out of a message

After a storm leaves 312 open baggage reports at Juniper Air's desk, two people cannot read every traveler's message from top to bottom before acting. By changing one line in `desk-chat`'s **Instructions** box, the same model switches from writing replies to travelers to pulling four distinct kinds of facts out of Sam Whitaker's message.

## What to remember

- **Natural language processing (NLP):** the wider field of AI that works with human language.
- **Key phrase extraction:** finding the few words or phrases that carry the main points of a text (such as *yellow ribbon on handle* and *pine tree sticker* for Tom in the warehouse).
- **Entity detection:** finding the named things in a text — people, places, organizations, dates, and numbers — each with its type (such as `Sam Whitaker (Name)`, `JA 4829 (Bag tag number)`, and `Thursday (Date)`).
- **Sentiment analysis:** deciding whether a text sounds `Positive`, `Negative`, `Neutral`, or `Mixed`.
- **Summarization:** making a text shorter while keeping its main points (turning an 84-word paragraph into one crisp sentence).

## For Exam AI-901

- **Key phrase extraction vs. entity detection** is a common look-alike pair:
  - Ask for **key phrase extraction** when you need the **main points** (including descriptive objects like a yellow ribbon).
  - Ask for **entity detection** when you need **typed named values** (people, places, dates, times, IDs) to fill fields or flag deadlines automatically.
- **Choose by what needs to come back:** searchable main points, typed values, one tone label, or a shorter text for a person to scan.
- Do not sort urgent support queues by negative sentiment alone — a calm, polite message can still carry an urgent need.

## Files in this folder

- `sam-message.txt` — Sam Whitaker's baggage desk message (84 words plus signature).
- `team-instructions.txt` — the one-line Instructions switch that tells `desk-chat` to read for the desk team instead of replying to travelers.
- `requests.txt` — the four short requests to send in your Microsoft Foundry chat playground.
- `technique-card.md` — side-by-side table of all four techniques, what each returns, Sam's results, what the desk does with each, and step-by-step playground instructions.

Nothing needs to be installed or created in Azure for this lesson — everything runs in your existing `desk-chat` chat playground.
