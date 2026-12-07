# 06-02 How the machine finds what matters: from counting words to meaning

Sam's bag did not arrive on flight 417, and his message is one of 312 at Juniper Air's baggage desk. You'd spot his yellow ribbon at once. A machine sees a row of words that all look alike. This lesson follows Sam's message through the steps a machine uses to find the few words that matter, and shows where a label such as the mood, and a summary in new words, come from.

## What to remember
- **Tokens:** before anything is counted, the text is cut into small pieces. In the lesson every word is one token.
- **Stop word:** a very common word such as "the", "a", "on" or "is". It holds a sentence together but says little about what the text is about, so it is dropped before counting. Each language has its own list, and "not" is on the English one.
- **Lemmatization:** every word is brought to its dictionary form, so "arrived" and "arrive", or "came" and "comes", count as one word. Cutting the ending off would fix "arrived", but "came" has no ending to cut.
- **TF-IDF:** a word scores high when this message uses it often and the other messages rarely do. A word that every message uses scores zero.
- **Text classification:** a label such as positive, negative, neutral or mixed comes from a model trained on many messages that people labeled by hand. Counting alone can't read "not happy" as unhappy.
- **Extractive summarization:** the summary is made of the writer's own sentences, picked by the key words they hold.
- **Abstractive summarization:** the summary is written fresh, in new words. It reads better, and it can say something the writer never said.

## For the exam
- A question about the words that set one document apart from the rest of a collection points to **TF-IDF**.
- A summary that must hold only the writer's own words is **extractive**; a summary in new words is **abstractive**.
- A label for the whole text (the sentiment, or a topic) is **text classification**, learned from labeled examples.

## Files
- `word-counts.md`: Sam's message counted three ways (as written, cleaned, and scored against the inbox), with the numbers shown in the lesson.
- `practice-question.md`: an exam-style practice question with every option explained.

This lesson has nothing to install or run.
