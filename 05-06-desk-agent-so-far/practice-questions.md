# Module 5 practice questions: agents, tools and grounding

Five practice questions in the style of exam AI-901. Answer each one before you read the explanation, and say why every other option is wrong.

## Question 1

**Exam skill:** Identify scenarios for common AI workloads, including generative and agentic AI.

Rosa lists four jobs she wants the desk's AI to take on.

Which job needs an agent, not a chat model alone?

- A. Rewrite a reply to Sam in a kinder tone
- B. Find the reports on their fifth day in the reports file, and email each traveler an update
- C. Shorten a long traveler message to two sentences
- D. Answer every traveler in the desk's voice, in three sentences at most

**Answer: B.**

- A is wrong: the reply to rewrite is in the message itself, and a chat model writes new text from the text in front of it. Asked to rewrite a reply, the desk's own agent took no step at all: it decided no tool was needed.
- B is right: nobody hands the reports over. The job has to open a file and count, which a tool does, and then send email, which is an action. A model that uses tools to finish a task is an agent.
- C is wrong: shortening is writing from text that is already there. No file, no search, no action: a chat model does it alone.
- D is wrong: that is a standing rule, set once in the system prompt and sent ahead of every message. A chat model with instructions already does it.

## Question 2

**Exam skill:** Create and test a single-agent solution in the Foundry portal.

Alex attaches the baggage policy's knowledge base to a new agent and asks it a rule question in the agent playground. The reply sounds right.

How can Alex see whether the agent looked in the policy for this reply?

- A. The reply gives a dollar figure
- B. The knowledge base is listed on the agent's page
- C. The run shows a knowledge step above the reply, and a marker names the policy file
- D. The reply is longer than the agent's earlier replies

**Answer: C.**

- A is wrong: a model can write a figure itself, word by word like every other word. A number that sounds right is no proof that it came from the policy.
- B is wrong: attached does not mean used. The agent decides when to use a tool, and an agent can have a knowledge base listed on its page and never look in it.
- C is right: testing an agent means reading its run. The knowledge step shows that the search ran and what it brought back, and the marker is a citation, a note that names the document the answer came from.
- D is wrong: the length of a reply comes from the instructions and the output limit, not from where its facts came from.

## Question 3

**Exam skill:** Create and test a single-agent solution in the Foundry portal.

Thornbury Ferries attached a knowledge base of its refund rules to its agent. In every test run there is no knowledge step, and the replies tell passengers to call the office.

What should the developer change first?

- A. Add a line to the agent's instructions: answer refund questions from the knowledge base, and say so
- B. Retrain the agent's model on the refund rules
- C. Upload the refund rules again, as a second knowledge source
- D. Switch the agent to a larger model

**Answer: A.**

- A is right: the agent decides when to use a tool, and nothing in its instructions sends it to the knowledge base. One line that says where to look is what makes it search.
- B is wrong: training changes the model itself, and that is not how an agent answers from documents. The passages that fit are found and handed over with each question; a retrained model still would not search.
- C is wrong: the rules are already cut into chunks and indexed. A second copy is one more source the agent will not look at, and it takes room on the search service.
- D is wrong: a larger model costs more on every message, and it still uses a tool only when its instructions and the question call for one.

## Question 4

**Exam skill:** Create a lightweight client application for an agent.

Alex's app reaches `baggage-desk-agent` through the project, signed in. Rosa asks whether the app must send the desk's instructions and the baggage policy with every question.

What does the app send with each question?

- A. The desk's instructions and the policy's text, then the question
- B. The model's deployment name and the system prompt
- C. The policy's PDF, uploaded again
- D. Only the question, plus the conversation's id when it continues one

**Answer: D.**

- A is wrong: that is how a chat app works, sending the system prompt with every request. The agent keeps its own instructions and searches its own knowledge base, so the app would send them twice.
- B is wrong: the app asks the project for a client tied to the agent by its name, and the agent brings its own model. Naming the model's deployment would reach the model without the policy.
- C is wrong: the policy was uploaded once, cut into chunks and indexed ahead of any question. Uploading it with each question changes nothing.
- D is right: the agent brings its model, instructions, tools and knowledge. The app sends the question, and the conversation's id lets the service hand the earlier turns to the agent.

## Question 5

**Exam skill:** Create a lightweight client application for an agent.

A developer at Marlowe Rail calls a chat model deployment with its key, and it answers. The same app and key, pointed at the company's agent, which answers from a knowledge base, get the request refused.

What explains the refusal?

- A. The key has expired
- B. The agent's knowledge tool takes a Microsoft Entra ID sign-in, not a key
- C. The app didn't send the agent's instructions
- D. The deployment's tokens-per-minute limit was reached

**Answer: B.**

- A is wrong: the same key worked on the model a moment before. Nothing is wrong with the key: this agent turns keys away.
- B is right: this agent reads its documents through a tool whose connection asks who is calling, so it needs a sign-in. In Python, `DefaultAzureCredential` finds the sign-in already on the computer.
- C is wrong: the agent keeps its own instructions. What was refused is how the app proved who it is, not what it asked.
- D is wrong: a limit refuses requests past its tokens in one minute, until the minute is over. It does not refuse a request because of how it signs in.
