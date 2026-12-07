# 02-05 Settings that change the answer: temperature and max output tokens

Two numbers beside the chat in desk-chat's playground change every reply it writes to Sam. Rosa wants all 312 travelers to get the same sound reply. In this lesson you open the playground's parameters, send Sam's question at temperature 1, at the top of the slider (2) and at 0, and then cap the reply's length.

## What to remember
- **Parameter:** a setting sent with each message that changes how the model answers.
- **Temperature:** how much chance goes into picking each next token. Turned up, unlikely pieces get in and the reply wanders; it is never better informed, because the model knows nothing more. Turned down to 0, the likeliest piece always wins and the same question brings back the same reply.
- **Max output tokens** (Max Completion Tokens in the playground): the most tokens the reply may have. The model stops when it gets there, even in the middle of a sentence.

## What the runs showed
- At the default, temperature 1, the reply asks for Sam's report number and bag tag number.
- At 2, eight replies in eight new chats each opened like the desk and then wandered: one sent Sam to "guest services", one ended in a sentence nobody at the desk would send. None knew more.
- At one point of a reply, right after "report number or bag tag number", the likely next pieces stayed the same at both temperatures; at 2 the unlikely ones just got a bigger share (the comma from about 2 % to about 9 %).
- At 0, two new chats gave the same reply, word for word.
- With the cap at 100, the playground's lowest value, the reply came back whole: it used only 35 output tokens (the other 181 tokens of the count were the input).
- Sent straight to the same model with a cap of 10 tokens, the reply stopped at "I'm sorry your bag did not arrive. Please send".

Values as shown on the recording day; a playground's limits can change.

## For the exam
Temperature: how varied the answer is. Max output tokens: how long it may be. Neither makes the model know more.

## Files
- `settings-card.md`: the four settings of the playground, what each does, and the values the desk chose.

This lesson has nothing to install or run.
