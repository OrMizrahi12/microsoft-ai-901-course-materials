# Token exercise

desk-chat's model cuts text into tokens the same way every time. Try to guess how before you open each answer.

## 1. Sam's question
> My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?

How many tokens? Which pieces are not words?

<details>
<summary>Answer</summary>

**26 tokens.** Most pieces are whole words. The full stop, the comma and the question mark each get a token of their own, and so does the space before 417 (that is why the lesson shows 25 chips: the lone space rides along with the number).

My · bag · did · not · arrive · on · flight · (space) · 417 · on · Friday · evening · . · Where · is · it · , · and · what · can · I · buy · until · it · comes · ?

</details>

## 2. Whole or cut?
For each word, guess: one token, or more?

| Word | Your guess |
|---|---|
| bag | |
| Whitaker | |
| Lakeport | |
| Juniper | |

<details>
<summary>Answer</summary>

| Word | Tokens |
|---|---|
| bag | 1: bag |
| Whitaker | 2: Whit + aker |
| Lakeport | 2: Lake + port |
| Juniper | 2: Jun + iper |

Short, common words stay whole. Names and rarer words are cut into pieces the model has seen often.

</details>

## 3. Think it through
The playground showed "Input 48" for Sam's question, but the question alone is 26 tokens. What are the other 22?

<details>
<summary>Answer</summary>

The instruction line ("You are an AI assistant that helps people find information.") is sent with every question, and the chat adds a few markers of its own around each message. All of it is part of the prompt, and all of it is counted.

</details>
