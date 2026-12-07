# 02-01 A model writes one token at a time

Sam's bag did not arrive on flight 417, and he asks the desk's model where it is and what he can buy until it comes. Ask desk-chat the same question three times, each in a new chat, and you get three different answers. This lesson shows why: the model does not look its answer up anywhere. It writes it, one small piece at a time.

## What to remember
- **Prompt:** the text you send to a model: your question, and anything you tell it first (in the playground, the instruction line too).
- **Completion:** the text the model writes back.
- **Token:** a small piece of text, often a whole word, sometimes part of one. Punctuation gets its own token. Sam's question is 26 tokens; the playground counts every answer in tokens, both what goes in and what comes out.
- **Tokenization:** cutting a text into tokens. It is fixed: the same text is always cut into the same tokens. A short, common word stays whole ("bag"); a rarer word is cut ("Whitaker" becomes "Whit" + "aker").
- **Language model:** a model that knows which words are likely to follow each other. It lists the likely next tokens, each with its share, picks one, adds it to the text, and lists again, one token at a time until the answer is done.

## Why one question gets different answers
At every token the model picks from the likely ones, partly by chance. In ten more runs of Sam's question, several began with the same sentence; at the next token, "Unfortunately" had 79.1 % and "To" had 12.1 %. The runs that took different tokens there never shared a sentence again.

For the desk, this means a figure in an answer (say, how much Sam may spend) would be the model's own, never the airline's. Nothing in desk-chat holds Juniper Air's rules.

## For the exam
Two different answers to one prompt point to the **pick by chance** of each next token, not to a search, not to different tokens (tokenization is fixed), and not to learning (a deployment does not change while you use it).

## Files
- `the-answers.md`: the four answers desk-chat gave in the lesson, word for word.
- `token-exercise.md`: guess how a sentence is cut into tokens, then check.
- `practice-question.md`: the exam-style question from the lesson, with every option explained.

Nothing to install or run.
