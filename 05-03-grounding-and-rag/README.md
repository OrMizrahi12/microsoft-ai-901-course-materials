# Lesson 05-03 — Why the model needs your documents: grounding and RAG

How can Juniper Air's baggage desk agent answer Sam from the airline's own policy, a document its model has never read — and does the model keep the policy once it has read it?

## Picture of an answer from documents

![The answer from documents](answer-from-documents.png)

A chat model does not learn your private documents when it reads them in a conversation. Instead, an application follows a two-row path:

### 1. Ahead of time, once
- **The documents**: your own files (such as Juniper Air's 10-section baggage policy).
- **The chunks**: the document is cut into small, focused pieces so each rule stays together (32 chunks for the policy, one per numbered paragraph, 9 to 58 words each).
- **The index**: an embedding (a list of numbers representing meaning) is created for every chunk, and all chunks are stored beside their embeddings so the right ones can be found quickly.

### 2. For every question
- **The question**: the traveler's message (for example, *"My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?"*).
- **The search (vector search)**: the question is turned into an embedding the same way, and the index returns the chunks whose embeddings sit closest in meaning — even when the traveler and the policy use different words (*"shirt"* and *"toothbrush"* vs. *"essentials"* and *"a change of clothes"*).
- **The passages**: the top matching chunks (with their section titles) are pulled out and handed over together with the question.
- **The model (unchanged)**: the same chat model (`desk-chat`) receives the instructions, the retrieved passages, and the question. Its weights do not change.
- **The answer + citation**: the model writes an answer grounded in those passages and names the section it used (for example, *section 4: Essentials while you wait*, up to $60 a day for up to five days with receipts).

Add more documents, and the same path works. A request sent without the retrieved passage knows nothing of the policy.

## Grounding vs. training

- **Grounding**: handing the model the facts it should answer from together with the question. The model itself stays untouched.
- **Training**: changing the model's own weights.

## Try it by hand

See [grounded-message.txt](grounded-message.txt) for the exact three-part message built by hand in this lesson:
1. A short instruction line asking the model to answer from the attached policy excerpt and name the section used.
2. Sections 4.1 through 4.3 of the Juniper Air Baggage Policy.
3. Sam's original question.

## Key terms

| Term | Meaning |
|---|---|
| **Grounding** | Giving a model the facts it should answer from so the answer rests on them. |
| **Retrieval-augmented generation (RAG)** | Finding the passages that fit a question first, then handing them to the model together with the question. |
| **Chunk** | A small piece of a document, sized to search and hand to the model. |
| **Index** | A prepared list of chunks stored with their embeddings so matching chunks are found fast. |
| **Vector search** | Searching for chunks by meaning by comparing their embeddings to the question's embedding. |
| **Citation** | A note in an answer that names the document or section a statement came from. |

## Practice question

Next month Juniper Air raises the essentials allowance from 60 to 75 dollars a day. The desk's agent answers from the policy through a search. What must change so that it tells travelers 75?

- **A.** Retrain the agent's model on the new policy so that it learns the new figure.
- **B.** Put the new policy in place of the old one so that it is cut into chunks and indexed again.
- **C.** Add *"the allowance is 75 dollars a day"* to the agent's instructions.
- **D.** Switch the agent to a larger, newer model.

<details>
<summary>Show answer</summary>

**B.** The model never learns the policy, so the answer is only as current as the passages the search hands over. Replacing the document, cutting it into chunks, and indexing it again gives every new question 75 with its citation while the model stays unchanged.

- **A** is wrong because grounding never changed the model, and even a retrained model would still be handed the old section 4.1 with 60.
- **C** fails because the old section 4.1 stays in the index, leaving the model with 75 in its instructions and 60 in the passage it cites.
- **D** fails because no model, large or small, has read Juniper Air's policy; a bigger model still receives the old passage.

</details>
