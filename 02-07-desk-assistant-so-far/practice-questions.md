# Practice questions: 02-07

Five exam-style items on models, prompts and deployments. Answer each one before you open its answer, and say why every other option is wrong.

## 1. Every reply in one shape

A desk assistant's replies are polite, but no two have the same shape. Some run long, and some never ask for the report number.

Rosa wants every reply in one shape. Which change helps most?

A. Add the line "Be consistent." to the system prompt
B. Add an example of a good reply to the system prompt
C. Raise max output tokens
D. Ask each traveler to describe the reply they want

<details>
<summary>Answer</summary>

**B. Add an example of a good reply to the system prompt.** An example gives the model a shape to copy. The system prompt goes ahead of every message, so every reply starts from it. The desk's own instructions end on exactly that, an example reply.

- A. It names the goal, but it gives the model no context and no shape to copy: it never says consistent with what.
- C. Max output tokens only stops a reply after a set number of tokens, even in the middle of a sentence. It caps length and cost, and leaves the shape alone.
- D. That uses the user prompt, what someone asks this time. A rule for every reply is the builder's, set once in the system prompt.

</details>

## 2. Capacity reserved ahead

Juniper Air plans to send every airport's traveler messages through one deployment. The traffic is heavy and steady, every day from six in the morning to midnight.

The airline wants capacity reserved ahead for that steady, predictable traffic. Which deployment type fits?

A. Global Batch
B. A provisioned type
C. Global Standard, with a lower temperature
D. A second deployment, of the largest model in the catalog

<details>
<summary>Answer</summary>

**B. A provisioned type.** The provisioned types reserve capacity ahead, paid for ahead, for heavy traffic that arrives all day, every day. Microsoft's page calls them predictable high throughput. In Foundry's list of deployment types, Global Provisioned Throughput is one of them.

- A. Batch sounds right for a big load, but it is for a pile of requests nobody waits for, with a 24-hour target. A traveler waits for every answer.
- C. Temperature only changes how much chance goes into each next token. It reserves no capacity and changes no limit.
- D. The biggest model is slower and costs more on every message, and a limit belongs to each deployment, not to a model's size.

</details>

## 3. More tokens than words

Under one of the desk assistant's replies, the playground's count shows 36 tokens of output. The reply itself is 32 words long.

Why are there more tokens than words?

A. Every letter of the reply is one token
B. Some words are cut into pieces, and marks like periods are tokens too
C. The count adds the earlier chats the model remembers
D. The temperature setting adds extra tokens for variety

<details>
<summary>Answer</summary>

**B. Some words are cut into pieces, and marks like periods are tokens too.** The model reads and writes in tokens. A common word is one token, a longer word can be cut into pieces, and a period is a piece of its own, so the count runs past the words.

- A. If every letter were a token, 32 words would come to well over a hundred. A token is a piece of text, often a whole word or a part of one.
- C. The model keeps nothing between chats: a new chat starts without the earlier messages, and the output count is the reply's own. (The playground's total under a reply also counts the instructions and the question as input; this item uses the output alone.)
- D. Temperature only sets how much chance goes into each pick of the next token. It chooses among the likely pieces and adds none.

</details>

## 4. A voicemail

Sam leaves the desk a voicemail, and Alex wants a model that takes in the recording itself.

Where should Alex check whether a model in Foundry takes in sound?

A. The benchmark ranking
B. The model's card in the model catalog
C. desk-chat's deployment details page
D. The settings pane in the playground

<details>
<summary>Answer</summary>

**B. The model's card in the model catalog.** A model's card says what the model is good at, what it takes in and what it costs. gpt-4.1-mini's card lists its input type as text and image: desk-chat can read Sam's photo, and his voicemail needs another model.

- A. A benchmark scores models on a standard test, so it says how well a model does, never what it takes in.
- C. The details page shows what was chosen for one copy: its name, model version, type and limit.
- D. The settings there change how steady and how long a reply is. None of them adds a kind of input.

</details>

## 5. Two names

On desk-chat's details page in Foundry, Alex reads two names: desk-chat and gpt-4.1-mini.

Which statement is true?

A. desk-chat is the name Alex chose, and gpt-4.1-mini is its maker's name for the model
B. Both names were set by Microsoft when the project was made
C. desk-chat is a newer version of gpt-4.1-mini
D. gpt-4.1-mini is the name of the Foundry project

<details>
<summary>Answer</summary>

**A.** A deployment is your own running copy of a model, under a name you choose, and the model keeps its maker's name.

- B. Both names sit on a Microsoft page, but desk-chat was typed by hand under Custom settings. Default settings would have named the copy after the model.
- C. That mixes up a name and a version. The version has its own line on the same page: the dated release the copy runs.
- D. The project is juniper-desk, the place that keeps the desk's work together. gpt-4.1-mini is the model the copy runs.

</details>
