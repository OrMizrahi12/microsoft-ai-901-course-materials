# Settings card

The parameters pane of a chat playground in Microsoft Foundry holds four settings. Each one travels with every message and changes how the model answers. A change applies to the next message; there is no Save button.

## The four settings
| Setting | What it does | Default (as shown on the recording day) |
|---|---|---|
| Past messages included | How many earlier messages of the chat go along with the new one | 10 (range 1 to 20) |
| Max Completion Tokens | The most tokens the reply may have. Its name outside the playground: **max output tokens** | 13107 (range 100 to 32768) |
| Temperature | How much chance goes into picking each next token | 1 (range 0 to 2) |
| Top P | A second way to shape the same chance | 1 |

## Temperature
- Low (down to 0): the likeliest pieces win, so the same question brings back the same steady reply. Use it where every answer must be the same and sound, such as a support desk.
- Higher: unlikely pieces get more of the chance, so replies vary more. Use it for drafts and ideas.
- Never for better facts: the model knows nothing more at 2 than at 1. Turned up, a reply only wanders further.
- Move Temperature or Top P, not both.
- Some newer models, the ones made to think before they answer, have no temperature setting at all.

## Max output tokens
- A cap, not a target: the model never aims for it. When the reply reaches it, the model stops, even in the middle of a sentence.
- It counts only the reply. The count under a reply in the playground also includes the input (the system prompt and the question).
- It limits length and cost: every output token is paid for, so a cap also caps what a runaway reply costs.
- How long a good reply is comes from the instructions, not from the cap.

## The desk's settings
| Setting | Value | Why |
|---|---|---|
| Temperature | 0 | Every traveler gets the same sound reply |
| Max output tokens | 300 | Far more than a good reply needs (about 35 tokens), and it still stops a reply that wanders off |
| Top P | 1 (left alone) | Move one of the two, not both |
| Past messages included | 10 (left alone) | Not part of this choice |

## For the exam
Keep the two apart: **temperature** is how varied the answer is; **max output tokens** is how long it may be.
