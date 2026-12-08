# Comparison Card: Chat Model vs. Azure Language

Use this card whenever you decide whether a text job belongs to a chat model (such as `desk-chat`) or to a purpose-built service in Foundry Tools (such as **Azure Language**).

## Side-by-side comparison

| Question | `desk-chat` (chat model) | Azure Language (purpose-built tool) |
|---|---|---|
| **What it can do** | Almost any text job you can ask for (replies, custom notes, summaries, open questions) | A fixed list of jobs, such as language detection and hiding personally identifiable information (PII) |
| **What it returns** | Natural-language wording written fresh on each run | Structured JSON entries with fixed keys (for example, language name, two-letter ISO 639-1 code, and score) |
| **Same every run?** | The facts usually match, while the wording, labels, and layout shift between runs | The exact same result in the exact same structure every run |
| **Confidence score?** | Does not say how sure it is | Returns a confidence score from `0` to `1` (shown as a percentage in the playground) |
| **Best read by** | A person (who adapts easily to different wording) | A program (which looks in one fixed place for one fixed key) |

## The rule

> **If a program acts on the result, use the purpose-built tool: same form every run, with a score.**

Keep the chat model when a person reads the reply and needs flexible, natural language (such as drafting a polite Spanish reply to a traveler or writing a custom one-line note for a teammate).

---

## Try it three times in your own playground

Open your `desk-chat` chat playground with its default settings. Start a **New chat**, paste the exact block below, and click **Send**. Repeat in two more **New chat** windows and compare the headings, bullet order, labels, and wording across all three answers.

```text
Which language is this message in, and which personal details does it hold?

Buenos días. Les escribo porque mi maleta no llegó en el vuelo 451. La etiqueta es JA 7352 y mi informe es el R-1002. Dentro está mi insulina, y en el bolso de mano solo me queda insulina para un día. Entiendo que tienen muchos casos después de la tormenta, pero sin la insulina no puedo esperar mucho. Les agradecería que me avisaran hoy si la encuentran. Muchas gracias por su ayuda.
Un saludo, Inés Castillo
```

Then open **Build > Services > Language > Language Detection** in Microsoft Foundry and test the three sample messages included in this folder (`ines-message.txt`, `camille-message.txt`, and `sam-message.txt`). Run Inés's message three times in a row and check the **JSON** tab to confirm that the keys, two-letter code (`es`), and confidence score stay identical every time.

*(Every traveler name, address, phone number, e-mail address, and passport number in Juniper Air's sample messages is made up for this course.)*
