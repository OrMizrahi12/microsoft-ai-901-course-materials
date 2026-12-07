# Modules 3 and 4 practice questions: responsible AI, endpoints, keys and client apps

Five practice questions in the style of exam AI-901. Answer each one before you read the explanation, and say why every other option is wrong.

## Question 1

Objective: Create a lightweight chat client application by using the Foundry SDK

Corran Parcel's chat app is a short Python file on a support worker's laptop. Its model is deployed in Corran's Foundry project.

Where is the answer to a customer's question written?

- A. On the laptop, by a model the library installed with the app
- B. In Azure, by the deployment the request reaches at the endpoint; the app prints what comes back
- C. In the Foundry portal's playground, which the app opens in the background
- D. In the app's settings file, where earlier answers are kept

**Answer: B.**

- A is wrong: the library holds no model. It only writes the request; the model runs in Azure, which is why Azure counted a request sent from a file on your own computer.
- B is right: the app is a client. It sends the request over the internet to the endpoint, the deployment writes the answer in Azure, and the answer comes back to be printed.
- C is wrong: the playground is a page for trying a model by hand. An app's request goes straight to the endpoint, with no page open.
- D is wrong: the settings file holds values the app reads when it starts, such as the address. It keeps no answers, and each run starts a new chat with no earlier turns.

## Question 2

Objective: Create a lightweight chat client application by using the Foundry SDK

A developer at Wrenfield Library writes a chat app with the Foundry SDK. The code opens the library's Foundry project, then asks it for a client for the project's models.

Which address should the code open the project with?

- A. The Azure OpenAI endpoint of the Foundry resource
- B. The project endpoint, from the project's Home page
- C. The address of the Foundry portal in the browser
- D. The address of the model's card in the model catalog

**Answer: B.**

- A is wrong: that is the resource's address, the one a key app gives OpenAI's client together with a key. It reaches the resource's models and opens no project.
- B is right: the project has an address of its own, ending in the project's name. Through it the code reaches what is in the project, and asks it for a client for its models.
- C is wrong: that is the website you use in the browser. Code never goes through it, and the browser's sign-in is not the app's.
- D is wrong: a model card describes a model in the catalog. The request reaches your deployment in your own project, never the catalog.

## Question 3

Objective: Create a lightweight chat client application by using the Foundry SDK

Tamsin at Rookwood Rail copies the team's signed-in chat app to her new laptop. She's signed in to the Foundry portal in her browser. The app stops before any answer, and the last line of its error reads: Azure CLI not found.

What should Tamsin do?

- A. Paste the resource's key into the code
- B. Sign in to the Foundry portal again in her browser
- C. Install the Azure CLI and run az login with her own account
- D. Change the model line to the model's own name

**Answer: C.**

- A is wrong: the code never reads a key; DefaultAzureCredential looks for a sign-in. And a key typed into code travels with every copy and answers for whoever holds it.
- B is wrong: the browser's sign-in belongs to the browser. The code looks in a few set places on the computer, and the browser is not one of them.
- C is right: the Azure CLI leaves a sign-in on the computer that DefaultAzureCredential finds. With her own account, every question goes out under her name; she also needs her own role on the project.
- D is wrong: the run stopped before any request left the laptop. And a request names the deployment, never the model: the model's name is turned away as deployment not found.

## Question 4

Objective: Describe considerations for privacy and security in an AI solution

A developer at Saltmarsh Ferries pastes the chat app's API key into the team chat by mistake, and deletes the message a minute later.

What should the team do first?

- A. Nothing more: the message is gone, and the key works only for the developer's account
- B. Regenerate the key, and put the new key only where the app reads it
- C. Tell passengers that the app uses AI
- D. Lower the deployment's tokens-per-minute limit

**Answer: B.**

- A is wrong: a key is only a text. Anyone who copied it in that minute gets answers billed to the ferry company, under no name, and deleting the message deletes no copy.
- B is right: renewing the key is the only way to stop the old one. The new key goes only where the app reads it, because privacy and security asks that what the app holds is protected where it is stored.
- C is wrong: telling people they deal with AI is transparency. It does nothing about a key that is out.
- D is wrong: a limit only refuses or slows the requests past it in one minute. Whoever holds the key still gets answers.

## Question 5

Objective: Describe considerations for accountability in an AI solution

Pellbrook Water's chat app answers billing questions. It told a customer that a late fee would be waived, and it wasn't.

Which practice best supports accountability?

- A. Show a line telling customers that an AI assistant answers them
- B. Name a billing team that reviews complaints about the app's answers and decides every refund
- C. Hide account numbers in the chats the company saves
- D. Add to the app's instructions: you are responsible for every answer you give

**Answer: B.**

- A is wrong: that is transparency. People are told that they deal with AI and what it can't do, but it says nothing about who puts the fee right.
- B is right: people, never the AI, answer for what the system does. A named team that reviews and decides is accountability, just as a person on Rosa's team signs every payment at the baggage desk.
- C is wrong: hiding account numbers keeps personal data protected. That is privacy and security.
- D is wrong: an instruction changes how the model writes, not who answers. A model can't waive a fee or pay anything back, and the company still answers for it.
