# 07-04 Talk to it: a spoken question in, a spoken answer out

From ten at night to six in the morning, nobody from Rosa's two-person baggage desk team is online. In this lesson, you turn **Voice mode** on for Juniper Air's `baggage-desk-agent` (moving from **version 9** to **version 10** while leaving the published **version 7** untouched), hold a two-turn spoken conversation in Foundry's agent playground, switch closed captions on for a follow-up question, and read the written transcript afterward.

## What to remember
- **Voice Live** (Azure Speech Voice Live): the part of Azure Speech that runs a live spoken conversation between a person and an agent. Under **Speech input**, Azure Speech recognizes what the caller says and writes it down as text (**Auto-detect** lets a traveler call in Spanish as well as English). Under **Speech output**, a named neural voice (**Ava Dragon HD Latest**) reads the agent's reply back out loud.
- **Speech-to-speech**: a spoken question in and a spoken answer out, with nothing to type or read. Inside the frame, `baggage-desk-agent` stays unchanged: `desk-chat` still reads text, its instructions and tools stay as they were, and `baggage-policy-kb` still supplies the baggage rules ($60 per day for up to five days, with receipts, approved by a team member).
- **Agent versions and cost**: Voice mode is stored inside the agent version. Saving creates **version 10** while **version 7** stays published, so the team's live page keeps answering typed messages unchanged. Idle voice settings cost **$0.00/hour**; Voice Live bills per 1,000 audio input/output tokens only while a call runs (plus the underlying model tokens).
- **Inclusiveness and the written transcript**: a night line that only speaks shuts out travelers who cannot hear the answer (Responsible AI rule 02 — *a way in for every traveler, by voice and by text*). Ending the call shows the full written transcript on the page: both the foundation for a second way in and a quick way to check what speech recognition heard.

## Files in this kit
- `set-up-steps.md` — the seven numbered steps matching the lesson's plates, plus four troubleshooting notes.
- `questions-to-ask.md` — six baggage-policy questions to ask aloud, plus the lesson's decision practice question with every option explained.
