# 02-03 System prompt and user prompt: tell the model who it is and what you want

Sam bought a shirt and a toothbrush while his bag was missing, and he asks Juniper Air's baggage desk to pay him back. Out of the box, desk-chat answers him like a polite stranger. Told only that it works for Juniper Air, it turns his claim down in the airline's name, a decision the airline's policy leaves to a person on the baggage desk team. In this lesson you write the standing text that makes desk-chat answer as the desk, and you find out what the model really receives with each message.

## What to remember
- **User prompt:** what the person types this time, their question or message. Sam's message about the receipt is a user prompt.
- **System prompt:** the standing text that tells the model who it is and which rules to follow. It goes in front of every user prompt, so every reply starts from it. In the Microsoft Foundry playground it sits in the box labeled **Instructions**, and a change there applies to the next message, with no save button.
- **A good system prompt** says who the model is, who writes to it and why, what it must never do (one rule per sentence), and what a good reply looks like: the length, and one example reply. An example shows the length and the tone at once.
- **Conversation history:** the earlier messages and replies of a chat, sent again with each new question. The model itself keeps nothing between messages. Inside one chat it could name Sam's tag, JA 4829, because his earlier message was sent again; in a new chat it could not, because a new chat starts with the system prompt alone.
- **Past messages included** (in the playground's settings) decides how many earlier messages of the chat travel with each new one.

## For the exam
When a model seems to remember something from earlier in a chat, look for the **conversation history**: the app sent the earlier turns again. The **system prompt** is the builder's standing text, the same for every user, so it holds nobody's personal details. The **user prompt** is the one message being asked now.

## Files
- `system-prompt.txt`: the desk assistant's system prompt, word for word as it is pasted into desk-chat's Instructions box. Later lessons use the same text.
- `prompt-checklist.md`: a one-page checklist for writing a system prompt and a user prompt.

This lesson has nothing to install or run.
