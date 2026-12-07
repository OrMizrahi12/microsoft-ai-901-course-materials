# Prompt checklist

Use it before you paste a system prompt into the Instructions box, and before you send a user prompt.

## The system prompt (written once, sent with every message)
- [ ] **Who it is.** One sentence that gives the model its role. *You are the assistant of Juniper Air's baggage desk.*
- [ ] **Who writes to it, and why.** The people it answers and what state they are in. *Travelers whose checked bag did not arrive, or arrived damaged; often tired and worried.*
- [ ] **What it must never do.** One rule per sentence. *Never approve, promise or refuse a payment. A person on the baggage desk team decides every claim.*
- [ ] **What it may ask for.** *If you need the report number or bag tag number, ask for it.*
- [ ] **Where it stops.** *If a question is not about a checked bag, say that you can only help with bags.*
- [ ] **What a good reply looks like.** The length, and one example reply. An example shows the length and the tone at once.
- [ ] **No facts it must not state.** A system prompt says how the assistant behaves. It is not where the policy itself goes.

## The user prompt (one message, sent this time)
- [ ] One clear question.
- [ ] The details the answer needs (what happened, the amount, the tag or report number).
- [ ] Specific words, not "it" or "that thing".

## Remember
- The model keeps nothing between messages. Inside one chat, the earlier messages and replies (the conversation history) are sent again with each new question.
- A new chat starts with the system prompt alone. Anything said in the old chat has to be said again.
- In the playground, "Past messages included" sets how many earlier messages travel with each new one.
