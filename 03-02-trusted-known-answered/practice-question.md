# Practice question: 03-02

A traveler writes to Juniper Air's assistant: "I'm SO angry I could scream. Where is my bag?!" The desk's content filter lets the message through and the assistant answers it. A colleague says the filter must be broken, because it didn't stop an angry message. What is true?

A. The filter is broken: a content filter should block every angry or rude message.
B. The filter works: it blocks a message only when one of the kinds of harm it looks for (hate, self-harm, sexual, violence) is rated medium or worse, and anger alone is none of them.
C. The filter only checks the model's replies, so it never sees what travelers write.

<details>
<summary>Answer</summary>

**B. The filter works.** A content filter blocks harmful text, not strong feelings. Foundry's default guardrail looks for four kinds of harm and blocks one rated medium or worse. An angry traveler who threatens nobody should get an answer, and that is what the desk wants.

- A is the tempting pick, because the message is loud. But blocking every angry traveler would shut out the people who most need help.
- C is wrong: the filter checks at two points, the message on its way in and the model's reply on its way out.

</details>
