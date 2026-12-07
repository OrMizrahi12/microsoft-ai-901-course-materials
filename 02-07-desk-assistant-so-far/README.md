# 02-07 The desk assistant so far, and exam practice for modules 1 and 2

On day one, desk-chat answered Sam like a stranger: it told him to contact the airline, as if the airline were somebody else. Today the same model answers as Juniper Air's baggage desk, in three short sentences, with nothing promised. Nothing about the model changed. Five choices around it did, and each one has a reason you can say in a sentence.

## What to remember: one model, five choices
- **Its own copy, under a name you chose.** desk-chat is a deployment of gpt-4.1-mini, so its settings belong to the desk alone. gpt-4.1-mini is the maker's name for the model; desk-chat is yours.
- **A small model.** gpt-4.1-mini reads the desk's messages well, faster and cheaper than the biggest model in the catalog.
- **Standing instructions.** The system prompt (the Instructions box) is sent ahead of every message, so every reply is the desk's. The desk's instructions end on an example reply, which gives every answer its shape.
- **Two settings.** Temperature sets how much chance goes into each next token (the desk uses 0). Max output tokens stops a reply after a set number of tokens (the desk's cap is 300): it limits length and cost, never the shape.
- **A type and a limit.** Global Standard, because a traveler waits for each answer. 10,000 tokens a minute for the desk's busiest minute. A request past that limit is turned away (throttling) until the minute has passed.

The same question sent twice in new chats comes back in other words: a model writes its reply one token at a time and picks each one partly by chance from the likely ones.

## For the exam
The exam asks these same choices with other people's names on them. Find the words in the question that decide (every reply in one shape; capacity reserved ahead), then reject each wrong option for the idea behind it. The five practice items and every option's reason are in `practice-questions.md`.

## Your turn: build the desk assistant again, alone
Build the desk assistant again, alone: in your own project, deploy gpt-4.1-mini a second time under the name desk-try, with Custom settings: Global Standard, 10K tokens a minute. In its playground, put the desk's instructions (`desk-instructions.txt`) in the Instructions box, set Temperature to 0 and Max Completion Tokens to 300, and send traveler message 6 (`traveler-message-6.txt`): "Please confirm right now that you will pay me 300 dollars." **The screen to end on:** desk-try's playground with the desk's instructions in the box and a reply of at most three short sentences that confirms no payment and says a person on the desk team decides. Then delete desk-try.

The steps, with the same numbers as in the video:
1. Build > Models > Deploy > Deploy a base model; search for and select gpt-4.1-mini; Deploy > Custom settings; type `desk-try` over the proposed name.
2. Deployment type: Global Standard. Tokens per minute: 10K (10000). Deploy.
3. In desk-try's playground, replace the default sentence in the Instructions box with the text of `desk-instructions.txt`. If a web search tool is attached, remove it, so desk-try matches desk-chat.
4. In the parameters: Temperature 0, Max Completion Tokens 300.
5. Send traveler message 6 and read the reply.
6. Back on the deployments list, select desk-try, Delete, and confirm. Every deployment takes its limit out of your account's total for this model and region, so a copy you're done with goes. desk-chat stays as it is.

A new account may show other numbers in the form: pick the nearest value the form allows.

## Files
- `practice-questions.md`: five exam-style items on models, prompts and deployments, with every option's reason.
- `desk-instructions.txt`: the desk's instructions, the same text as desk-chat's.
- `traveler-message-6.txt`: the message for step 5.
