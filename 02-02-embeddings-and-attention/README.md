# 02-02 How the model knows which word fits: embeddings and attention

Sam writes: "My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?" You know at once that "it" means his bag. This lesson shows how a model works that out.

## What to remember
- **Vector:** each token gets a list of numbers, always in the same order. On its own, a list is just numbers.
- **Embedding:** a token's list of numbers that stands for its meaning. Words with close meanings (bag, suitcase, luggage) get lists that sit close together. The model learns these numbers from a huge amount of text; nobody types them in.
- **Attention mechanism:** when the model works on a token, it gives every earlier token a weight (a lot, a little, or almost nothing) and mixes their meanings into this token's list. That is how "it" takes its meaning from "bag", and how "tag" in "the bag tag" is read as a label.
- **Transformer:** the design that repeats these rounds many times, then picks the next token. The new token joins the text, and everything runs again for the token after it. It's the T in GPT.

## For the exam
A question about **meaning** (similar words treated alike) points to **embeddings**. A question about **context** (which earlier word matters) points to **attention**. Tokenization only cuts text into pieces; picking the next token by chance comes last.

The attention weights drawn in the lesson are a picture of the idea; a real model works out its own.

## Files
This lesson has nothing to install or run. The practice question is in `practice-question.md`.
