# Practice question: 02-02

A traveler writes "my suitcase never showed up", and the desk assistant treats that just like "my bag". Which part of the model makes that possible?

A. Tokenization
B. Embeddings
C. Attention
D. Picking the next token by chance

<details>
<summary>Answer</summary>

**B. Embeddings.** Suitcase and bag get lists of numbers that sit close together, so the model treats them alike.

- A. Tokenization only cuts the text into pieces; it never knows what a piece means.
- C. Attention links a word to the words around it, but this traveler never wrote "bag", so there is nothing in the message to link to.
- D. The pick by chance comes last, after the meaning is already in place.

</details>
