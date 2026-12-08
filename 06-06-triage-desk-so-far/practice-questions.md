# Module 6 practice: text analysis

Five exam-style items on text analysis. Answer each before you read the explanations.

## 1 · Describe common text analysis techniques

Tom in the found-bags warehouse wants a short list for each message of what the traveler says about the bag, such as "yellow ribbon" and "round green sticker", to search the shelves by.

**Which technique gives him the main points of each message?**

- A. Entity detection
- B. Key phrase extraction
- C. Sentiment analysis
- D. Summarization

**Answer: B.**
- A is wrong: entity detection finds the named things in a text — its people, places, dates, and numbers. On Sam's message it gave Thursday and flight 417, and no ribbon.
- B is right: key phrase extraction finds the few words or phrases that carry a text's main points, and the ribbon is one of Sam's. The exam also calls it keyword extraction.
- C is wrong: sentiment analysis gives one label for how the writer feels; there is nothing in it to search a shelf by.
- D is wrong: summarization gives a shorter text to read — a sentence, not a list of things to look for.

## 2 · Describe common text analysis techniques

The triage app asks `desk-chat` for each message's summary: one English sentence of at most 15 words, written in its own words.

**Which kind of summary is this, and what should the team keep in mind?**

- A. Extractive: it may leave out a sentence that matters
- B. Abstractive: it may say something the traveler never wrote
- C. Extractive: it may say something the traveler never wrote
- D. Abstractive: it only repeats the traveler's own sentences

**Answer: B.**
- A is wrong: that risk belongs to extractive summaries, which keep some of the writer's sentences and drop others, but this summary is written fresh — no sentence of the message is kept as it is.
- B is right: a summary in new words, as a person would write it, is abstractive. It reads better, and because it is new text it can say something the traveler never said, so a person reads the message before acting on it.
- C is wrong: an extractive summary is made of the writer's own sentences, so it cannot put words in the traveler's mouth.
- D is wrong: that describes an extractive summary; an abstractive one writes new sentences.

## 3 · Describe common text analysis techniques

Quillon Freight counts the words in its delivery complaints. "Delayed", "delays", and "delay" are counted as three different words, so none of them reaches the top.

**Which step, before the counting, makes them count as one word?**

- A. Removing stop words
- B. Lemmatization
- C. TF-IDF
- D. Text classification

**Answer: B.**
- A is wrong: stop words are very common words that say little, such as "the" and "a". "Delay" is the point of the complaint, and dropping it would lose it.
- B is right: lemmatization brings each word back to its base form, so "delayed" and "delays" count as "delay", just as "arrived" becomes "arrive" and "came" becomes "come".
- C is wrong: TF-IDF scores words after they are counted; it would still see three words and score each on its own.
- D is wrong: text classification sorts a whole text into one label, such as negative; it does not change how words are counted.

## 4 · Build a lightweight application that includes text analysis

Ashby Bikes' app hides personal details in repair notes with Azure Language before each note is stored. With the service's defaults, it also hides the bike's brand name, which the mechanics need to read.

**What should the developer change?**

- A. Name the kinds of personal detail to hide, so Language looks only for those
- B. Ask a chat model to hide the personal details instead
- C. Store only the note's key phrases
- D. Skip the hiding for any note that names a brand

**Answer: A.**
- A is right: with no list, Azure Language looks for every kind of detail it knows, companies among them, and a brand reads as a company's name. Naming the kinds the shop counts as personal is how the desk's app got "navy" back.
- B is wrong: a chat model's words and form can change from run to run, and it never says how sure it is; a program that stores notes needs the same result in the same form every time.
- C is wrong: key phrases are a few words to search by; the note itself would be lost, and a name can still be one of the phrases.
- D is wrong: every note that names a brand would then be stored with its names and phone numbers. Personal data is kept only as far as the job needs.

## 5 · Build a lightweight application that includes text analysis

A Marrow Bay Ferries app reads each passenger email. It sends Spanish emails to the agent who reads Spanish and gives the shift lead a one-line summary. Personal details must never reach the chat model.

**How should the app use the two services?**

- A. Azure Language first, for the language and the hidden text; then the chat model, given only the hidden text
- B. The chat model first, with the whole email; then Azure Language on its summary
- C. The chat model alone, asked for the language and the summary, and to hide the details
- D. Azure Language for the language; the chat model gets the whole email for the summary

**Answer: A.**
- A is right: Azure Language finds the language in the same form every time and hides the details; the chat model then reads only the hidden text, exactly as the triage app hands `desk-chat` the hidden message.
- B is wrong: the chat model reads the whole email, details and all; and Azure Language, given an English summary, would find English, not the email's language.
- C is wrong: the language would come back in a different form on each run, with no score, so a program cannot route by it; and the details still reach the model.
- D is wrong: the language part is right, but the chat model gets personal details it does not need for a summary.
