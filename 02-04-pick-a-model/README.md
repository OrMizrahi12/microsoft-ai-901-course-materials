# 02-04 Pick a model for the job

Foundry's catalog offers hundreds of models, and Microsoft's benchmark ranking puts some far above the model behind desk-chat. Alex has to tell Rosa which model the baggage desk should run while 312 reports wait, and the whole trial must fit inside a new account's free credit. In this lesson you read a model's own card, weigh its scores against speed and price, and give the same desk job to two models: gpt-4.1-mini (desk-chat) and gpt-6.2-astra, the highest-quality OpenAI model on the ranking that day.

## What to remember
- **Model catalog:** every model you can deploy in Foundry, in one place, from Microsoft and many other makers.
- **Model card:** a model's own page. Its quick facts say what it takes in (**Input type**), what it gives back (**Output type**), its lifecycle (a **Legacy** model is being replaced and has a retirement date) and where to find its price.
- **Multimodal model:** a model that takes in more than text, such as pictures or sound. gpt-4.1-mini takes text and images, which is why desk-chat could read Sam's bag photo and his receipt. It cannot take Sam's voicemail: no model whose card lists only text and image can.
- **Benchmark:** a standard test every model takes, so their scores can be compared. The leaderboard ranks models by quality, safety, speed (tokens a second) and cost.
- **Small language model:** a model built small on purpose, such as Microsoft's Phi models. It answers faster and costs less, and is good enough for simpler jobs.

## What the two runs showed
Both models read Inés's message and gave the same three facts: Spanish, JA 7352, insulin.

| | desk-chat (gpt-4.1-mini) | desk-large (gpt-6.2-astra) |
|---|---|---|
| Quality on the leaderboard | 0.59 | 0.87 |
| Time | 2 s | 1 s |
| Tokens | 319 | 311 |
| Price per million tokens, in / out | $0.40 / $1.60 | $8 / $40 |
| One message | 0.016 cents | 0.32 cents |
| 312 messages | $0.05 | $1.00 |

Prices are Azure's public price list for Sweden Central, Global Standard, read on 6 December 2026; leaderboard values as shown on the filming day. Both change over time: read them again before you decide.

## For the exam
Pick by the job. First check on the model card that the model takes in what the job brings and gives back what you need. Then try the smallest model that does the job well, because it is faster and cheaper on every message. A higher benchmark score comes from hard tests; it earns its higher price only when the job is hard enough to need it (many reasoning steps, costly mistakes).

## Files
- `model-choice-card.md`: the three questions to ask, in order, before you pick a model.
- `practice-question.md`: one exam-style question, with every answer explained.

This lesson has nothing to install or run.
