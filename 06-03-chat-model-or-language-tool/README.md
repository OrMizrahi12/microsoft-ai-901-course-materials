# Lesson 06-03: Chat Model or Purpose-Built Tool? (Azure Language)

This folder holds the learner resources for Lesson 06-03 of the Microsoft AI-901 (Azure AI Fundamentals) course.

## Files in this folder

### Three messages in three languages
Paste each message into **Azure Language > Language Detection** in Microsoft Foundry (`Build > Services > Language`) to see the same structured JSON keys, two-letter language code, and confidence score returned every run:

- `ines-message.txt` — Spanish (`es`), Inés Castillo's lost-luggage message
- `camille-message.txt` — French (`fr`), Camille Laurent's lost-luggage message
- `sam-message.txt` — English (`en`), Sam Whitaker's lost-luggage message

### Comparison card
- `chat-model-vs-azure-language.md` — Side-by-side reference comparing a chat model (`desk-chat`) with Azure Language across capability, output form, consistency, confidence score, and best reader, plus the exact prompt to test three times in your own chat playground.

## Key terms from this lesson
- **Foundry Tools** — Ready-made Azure AI services, each built for one focused kind of work and reached through Foundry.
- **Azure Language** — An Azure service built for fixed text jobs, such as finding the language of a text or the personal details in it.
- **Language detection** — Finding out which language a text is written in.
- **Personally identifiable information (PII)** — Details that point to one person, such as a name, a phone number, or a passport number.
- **Redaction** — Hiding parts of a text, such as personal details, before it is stored or shown.

*(All names, addresses, phone numbers, e-mail addresses, and passport numbers in these sample messages are made up for this course.)*
