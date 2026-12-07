# Word counts of the desk's messages: 06-02

## The collection
The six English messages of the baggage desk's inbox: Sam (01), Dale (03), Hannah (05), Maya (06), Owen (07) and Ben (10). Each signature line is left out.

How the words are cut: lower case; words and numbers kept whole; a hyphenated word such as "hard-shell" counts as one.

## Sam's message
> Hello, my bag did not arrive on flight 417 on Friday evening. The bag tag is JA 4829 and my report number is R-1001. It is a navy hard-shell suitcase with a yellow ribbon on the handle, a scuff on the front corner and a round green sticker of a pine tree. I am staying in the city until Thursday and I have only the clothes I travelled in. Please tell me where my bag is and what I can buy until it comes.

## 1. Counted as written
84 words, 57 of them different.

| Word | Count |
|---|---|
| the | 5 |
| a | 5 |
| on | 4 |
| is | 4 |
| and | 4 |
| I | 4 |
| my | 3 |
| bag | 3 |

The most frequent words are the emptiest ones.

## 2. Cleaned
Stop words dropped (a standard English list: articles, pronouns, helping verbs, prepositions, and also "not" and "no"), and each word brought to its dictionary form (arrived → arrive, came and comes → come, staying → stay, travelled → travel, calls → call).

38 words are left. "bag" appears 3 times; every other word appears once, so "flight", "tag", "report" and "ribbon" all tie.

## 3. Scored against the inbox (TF-IDF)
How many of the six messages use the word:

| Word | Messages |
|---|---|
| ribbon | 1 (only Sam's) |
| bag | 2 |
| tag | 4 |
| flight | 6 |
| report | 6 |

Score = count in Sam's message × ln(6 ÷ messages that use the word)

| Word | Score in Sam's message |
|---|---|
| bag | 3.30 |
| 24 words only Sam wrote (yellow, ribbon, scuff, sticker, hello, ...) | 1.79 each |
| arrive, navy, please | 1.10 |
| 417, come, number, suitcase | 0.69 |
| tag | 0.41 |
| flight, report | 0 |

"hello" scores as high as "ribbon", because Hannah and Ben wrote "hi" instead. TF-IDF only counts: it has no idea what a word means.

## 4. Two summaries of Sam's message
**Extractive** (the two sentences with the highest summed word scores; Sam's five sentences score 8.3, 6.2, 23.3, 9.0 and 6.5):
> It is a navy hard-shell suitcase with a yellow ribbon on the handle, a scuff on the front corner and a round green sticker of a pine tree. I am staying in the city until Thursday and I have only the clothes I travelled in.

**Abstractive** (an example of the kind of line a trained model writes, written for this lesson):
> Sam's navy suitcase did not arrive on flight 417; he's in the city until Thursday and asks what he may buy.

The extractive summary dropped the sentence that says the bag did not arrive. The abstractive one says it plainly, but in words Sam never wrote.
