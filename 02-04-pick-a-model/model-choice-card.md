# Model choice card

Ask these in order. A model that fails a question is out before you look at the next one.

## 1. Does it take in what the job brings, and give back what you need?
- Open the model's card in the catalog and read **Input type** and **Output type** in its quick facts.
- Written messages need text in. A photo needs image in. A voicemail needs audio in.
- To compare two models' inputs side by side, tick both rows on the leaderboard and choose **Compare models**.
- Check **Lifecycle** too: a **Legacy** model has a retirement date, and its successor is chosen the same way.

## 2. Does it do this job well?
- Benchmarks tell you how hard a job a model handles. A high quality score matters when the job needs many reasoning steps and a mistake is costly.
- Then test the candidates on a few real examples of your own job. Results on your own job count more than any score.

## 3. Of the models that pass, which is smallest, fastest and cheapest?
- Price is per million tokens, with input and output priced separately. Every token of every message is billed at that price.
- Cost of one message = input tokens x input price + output tokens x output price.
- Multiply by the number of messages a day, a week or a month before you decide.

## The rule
If a model takes the job's input and does the job well, pick the smallest one, because it is faster and cheaper on every message. The newest, highest-scoring model earns its higher price only when the job is hard enough to need it.

## The desk's choice
| Job | What goes in | How hard | Model |
|---|---|---|---|
| Read a traveler's message for language, tag number and medicine | text | simple | a small model: desk-chat (gpt-4.1-mini) |
| Turn a voicemail into text | audio | simple | a model whose card lists audio in |
| Check a disputed payment against the whole policy and several receipts | text, images | many steps, costly mistakes | a top-scoring model, tested on a few cases first |
