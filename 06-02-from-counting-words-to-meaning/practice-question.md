# Practice question: 06-02

The baggage desk wants to tag each report with the few words that set it apart from all the other reports. "flight" appears in every report, so it should never be one of them. Which technique fits?

A. Stop word removal
B. Lemmatization
C. TF-IDF
D. Abstractive summarization

<details>
<summary>Answer</summary>

**C. TF-IDF.** It gives a word a high score when this report uses it often and the other reports rarely do, so a word that every report uses, such as "flight", scores zero.

- A. Stop word removal drops very common little words such as "the" and "a". "flight" is not a stop word, and dropping words does not rank the ones that are left.
- B. Lemmatization brings each word to its dictionary form, so "arrived" and "arrive" count as one. It changes how words are counted, not which ones matter.
- D. Abstractive summarization writes a new summary in new words. It does not pick out the report's key words.

</details>
