# Practice question: 02-01

Rosa sends the desk's model the same question twice, word for word, each time in a new chat, and gets two different answers. Why?

A. It searched a different website the second time.
B. The question was cut into different tokens the second time.
C. It picks each next token partly by chance from the likely ones.
D. It learned from the first question and changed its answer.

<details>
<summary>Answer</summary>

**C. It picks each next token partly by chance from the likely ones.** So the same question can take a different path.

- A. Nothing was looked up: desk-chat has no tool to search with.
- B. Tokenization is fixed: the same text always gets the same tokens.
- D. A deployment does not change while you use it, so the first chat taught it nothing.

</details>
