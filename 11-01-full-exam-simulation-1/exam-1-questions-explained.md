# Exam AI-901: Practice Exam 1 — Questions and Full Explanations

45 exam-style questions covering both domains of Exam AI-901 (Microsoft Azure AI Fundamentals), with the official objective and an explanation for every option.

- **Single-answer questions:** 41
- **Choose-two questions:** 4 (Questions 20, 30, 33, 41)
- **Pace:** 1 minute per question (45 minutes for 45 questions)

> **Tip:** Try `exam-1-simulator.html` first under the 60-second clock, then use this guide to review the options and objectives you missed.

---

## Question 1 (Single answer)

Fennick Grocers wants an assistant that checks a shopper's past orders, builds a weekly shopping list, and places the order when the shopper says yes.

**Which kind of AI workload is this?**

- **Option A:** Text analysis
- **Option B:** Agentic AI
- **Option C:** Computer vision
- **Option D:** Information extraction

**Correct answer:** Option B
**Objective:** `D1.3.1` — Identify scenarios for common AI workloads, including generative and agentic AI, text analysis, speech, computer vision, and information extraction

**Why:**
- **Option B (Correct):** An agent does more than answer: it looks up the past orders and places the order, so it uses tools to finish a task.
- **Option A (Incorrect):** Text analysis pulls facts out of written text, such as the names in it or how the writer feels. It places no order, so it can't finish this task.
- **Option C (Incorrect):** Computer vision works with pictures and video, and nothing in this task is a picture.
- **Option D (Incorrect):** Information extraction turns a document or a recording into named values, like the total on a receipt. Here steps are carried out, so extraction alone falls short.

---

## Question 2 (Single answer)

Brindlewood Clinics trains a model on ten years of booking records to give out free appointment slots. Patients from one district with the same symptoms are placed lower.

**Which responsible AI principle does this break?**

- **Option A:** Inclusiveness
- **Option B:** Transparency
- **Option C:** Reliability and safety
- **Option D:** Fairness

**Correct answer:** Option D
**Objective:** `D1.1.1` — Describe considerations for fairness in an AI solution

**Why:**
- **Option D (Correct):** Patients with the same need are treated worse because of where they live, so the model copied a slant in the old records. That is a question of fairness.
- **Option A (Incorrect):** Inclusiveness asks whether someone can't use the system at all. These patients do get a slot, so nobody is shut out.
- **Option B (Incorrect):** Transparency is about telling people they deal with AI and what it can't do. The harm here sits in the ranking itself.
- **Option C (Incorrect):** The model works exactly as it was trained, and it treats one group worse every time. So the problem is fairness, because the slant came from its examples.

---

## Question 3 (Single answer)

The Corvale City Library chat assistant must always answer in plain language and never give legal advice, whatever a visitor types.

**Where should the library put these rules?**

- **Option A:** In the system prompt
- **Option B:** In each user prompt
- **Option C:** In the temperature setting
- **Option D:** In the deployment name

**Correct answer:** Option A
**Objective:** `D2.1.1` — Create effective system and user prompts for generative AI models

**Why:**
- **Option A (Correct):** The system prompt is set once by the builder and sent ahead of every question, so the rules hold in every chat.
- **Option B (Incorrect):** A user prompt is what the visitor asks this time. The library can't count on every visitor typing the rules.
- **Option C (Incorrect):** Temperature sets how varied the answers are. It can't tell the model which topics to refuse.
- **Option D (Incorrect):** The deployment name only says which deployed model should answer, so it carries no rules.

---

## Question 4 (Single answer)

A claims handler at Kestrelbay Insurance asks a model the same question twice in the playground and gets two answers with different wording.

**What explains the difference?**

- **Option A:** The model looked the answer up in a different document
- **Option B:** The model learned from the first question and changed itself
- **Option C:** The model picks each next token by chance from the likely ones
- **Option D:** The deployment moved to another region between the two questions

**Correct answer:** Option C
**Objective:** `D1.2.1` — Describe how generative AI models work

**Why:**
- **Option C (Correct):** A model writes one token at a time and picks each one by chance from the likely ones. So the same question can come back in other words.
- **Option A (Incorrect):** A plain model looks nothing up. Its answer comes from patterns it learned, so there is no document to differ.
- **Option B (Incorrect):** A model doesn't change while you use it. It only sees what each request sends, so the first question taught it nothing.
- **Option D (Incorrect):** A region only says where the computers stand. The same model in any region still picks its tokens by chance.

---

## Question 5 (Single answer)

A developer at Wheelhaven Bikes opens a new Foundry project and wants to try prompts on a model before writing any code.

**What must the developer do first?**

- **Option A:** Store an API key in Azure Key Vault
- **Option B:** Install the Foundry SDK
- **Option C:** Deploy a model from the model catalog
- **Option D:** Publish an agent

**Correct answer:** Option C
**Objective:** `D2.1.2` — Deploy a model and interact with it in the Foundry portal

**Why:**
- **Option C (Correct):** A catalog entry can't answer anything. A deployment is your own running copy of the model, and the playground talks to a deployment.
- **Option A (Incorrect):** Key Vault is where code keeps keys safe. Trying prompts in the playground needs no code, so it needs no key from Key Vault.
- **Option B (Incorrect):** The SDK is a library for code. The playground lets you try prompts with nothing to install.
- **Option D (Incorrect):** Publishing gives a finished agent a fixed web address for apps. It comes after a model is deployed, never before.

---

## Question 6 (Single answer)

Tidemark Museum collects visitor comments. It wants a list of every person, place and date that each comment mentions.

**Which text analysis technique should it use?**

- **Option A:** Key phrase extraction
- **Option B:** Entity detection
- **Option C:** Sentiment analysis
- **Option D:** Language detection

**Correct answer:** Option B
**Objective:** `D1.3.2` — Describe common text analysis techniques, including keyword extraction, entity detection, sentiment analysis, and summarization

**Why:**
- **Option B (Correct):** Entity detection finds the named things in a text: people, places, organizations and dates. That is exactly the list the museum wants.
- **Option A (Incorrect):** Key phrase extraction finds the main points of a comment. It says what the comment is about, so it can miss a date or a name.
- **Option C (Incorrect):** Sentiment analysis says whether a comment sounds positive, negative or neutral, so it returns no names.
- **Option D (Incorrect):** Language detection says which language a comment is written in. It finds no names and no dates.

---

## Question 7 (Single answer)

Vellacott Law deployed the gpt-5.4-mini model and named the deployment contracts-chat. Its Python app sends prompts with the Responses API.

**Which value should the app send as the model?**

- **Option A:** gpt-5.4-mini
- **Option B:** The project endpoint
- **Option C:** The Foundry resource name
- **Option D:** contracts-chat

**Correct answer:** Option D
**Objective:** `D2.1.3` — Create a lightweight chat client application by using the Foundry SDK

**Why:**
- **Option D (Correct):** The request names your deployment, and the firm chose the name contracts-chat. So that's the value the app sends.
- **Option A (Incorrect):** gpt-5.4-mini is the name the maker gave the model. The request asks for a deployment, so a model name that no deployment carries fails.
- **Option B (Incorrect):** The endpoint is the web address the client already uses to reach the service. It can't choose which deployment answers.
- **Option C (Incorrect):** The resource name is part of the endpoint's address. It names the whole Azure resource, so it can't pick one deployment inside it.

---

## Question 8 (Single answer)

Oakvarren School District adds a voice-only phone assistant that parents use to report a child's absence.

**Which change best supports inclusiveness?**

- **Option A:** Offer a typed chat as a second way to report
- **Option B:** Raise the model's temperature
- **Option C:** Record which staff member reviews each report
- **Option D:** Tell parents they are talking to AI

**Correct answer:** Option A
**Objective:** `D1.1.4` — Describe considerations for inclusiveness in an AI solution

**Why:**
- **Option A (Correct):** A parent who can't hear or speak well can't use a voice-only line at all. A typed way in lets every parent report.
- **Option B (Incorrect):** Temperature only changes how varied the answers are, so it opens no door for anyone.
- **Option C (Incorrect):** Naming who reviews reports is accountability, because someone answers for the system. The voice-only door stays closed.
- **Option D (Incorrect):** Telling parents they talk to AI is transparency. It matters, and the line still shuts out parents who can't speak or hear on the phone.

---

## Question 9 (Single answer)

Kestrelbay Insurance saves call notes in a database. Before each note is saved, names and phone numbers must be hidden, the same way every time.

**Which approach fits best?**

- **Option A:** A chat model with a prompt that asks it to hide personal details
- **Option B:** Key phrase extraction
- **Option C:** Azure Language PII detection, which returns the redacted text
- **Option D:** Speech synthesis

**Correct answer:** Option C
**Objective:** `D2.2.1` — Build a lightweight application that includes text analysis

**Why:**
- **Option C (Correct):** Azure Language returns the same structured result each run. Its PII detection hands back the note with the personal details already hidden, so the database never sees them.
- **Option A (Incorrect):** A chat model can do this, but its wording may differ from run to run. A step that must behave the same way every time needs a fixed result.
- **Option B (Incorrect):** Key phrase extraction lists the main points of a note. It hides nothing, so the names would still be saved.
- **Option D (Incorrect):** Speech synthesis turns text into spoken audio. Nothing here needs to be heard, because the notes are already text.

---

## Question 10 (Single answer)

The Corvale City Library has 600 recorded talks from past years. It wants a written transcript of each one by next month.

**Which speech capability fits?**

- **Option A:** Real-time transcription
- **Option B:** Speech synthesis
- **Option C:** Turn detection
- **Option D:** Batch transcription

**Correct answer:** Option D
**Objective:** `D1.3.3` — Identify features and capabilities of speech recognition and speech synthesis

**Why:**
- **Option D (Correct):** Batch transcription writes down many recorded files later, as one job. The talks are already recorded, so nobody needs the text while anyone speaks.
- **Option A (Incorrect):** Real-time transcription writes speech down while the person is still speaking. These talks ended long ago.
- **Option B (Incorrect):** Speech synthesis goes the other way: text in, audio out. The library has audio and wants text.
- **Option C (Incorrect):** Turn detection is how a voice agent decides a person has finished speaking. It writes nothing down.

---

## Question 11 (Single answer)

Wheelhaven Bikes wants an assistant in its station app that answers short questions about rental rules, quickly and at low cost.

**Which kind of model fits best?**

- **Option A:** The largest language model in the catalog
- **Option B:** A small language model
- **Option C:** An image generation model
- **Option D:** An embedding model

**Correct answer:** Option B
**Objective:** `D1.2.2` — Identify an appropriate AI model, based on capabilities

**Why:**
- **Option B (Correct):** A small language model is faster and cheaper, and good enough for a simple, focused job like rental rules.
- **Option A (Incorrect):** The biggest model is rarely the right choice for a narrow job. Its breadth costs more and answers slower than rental rules need.
- **Option C (Incorrect):** An image generation model makes pictures from words, and the assistant answers in text.
- **Option D (Incorrect):** An embedding model turns text into lists of numbers for search. It writes no answers, so riders would get nothing to read.

---

## Question 12 (Single answer)

Tidemark Museum's agent answers questions about its exhibitions. Visitors also ask about today's weather and the traffic near the museum.

**Which tool should the museum add to the agent?**

- **Option A:** Web search
- **Option B:** Code Interpreter
- **Option C:** A higher max output tokens setting
- **Option D:** A second set of instructions

**Correct answer:** Option A
**Objective:** `D2.1.4` — Create and test a single-agent solution in the Foundry portal

**Why:**
- **Option A (Correct):** Web search is a knowledge tool that brings up-to-date information from the web. The model never learned today's weather in training, so it needs the tool.
- **Option B (Incorrect):** Code Interpreter writes and runs small programs, for example to add up numbers in a file. It brings no news from outside.
- **Option C (Incorrect):** Max output tokens only limits how long an answer can be. A longer answer is just as out of date.
- **Option D (Incorrect):** Instructions shape how the agent behaves. They can't hand the model today's facts, because nobody knows them when the instructions are written.

---

## Question 13 (Single answer)

Fennick Grocers uses cameras to spot spills in its aisles. Sometimes the system reports a spill where there is none, or misses a real one.

**Which practice best supports reliability and safety?**

- **Option A:** Delete the camera images after one week
- **Option B:** Put up signs saying the cameras use AI
- **Option C:** Name a manager who answers for the system
- **Option D:** Test it in real store conditions and send unsure results to a person

**Correct answer:** Option D
**Objective:** `D1.1.2` — Describe considerations for reliability and safety in an AI solution

**Why:**
- **Option D (Correct):** An AI system can be wrong, so it is tested where it will run. A result it isn't sure of goes to a person before anyone acts.
- **Option A (Incorrect):** Deleting images protects personal data. That is privacy and security, and it catches no missed spill.
- **Option B (Incorrect):** Signs tell shoppers they deal with AI, which is transparency. The detector stays exactly as wrong as before.
- **Option C (Incorrect):** A named manager is accountability, because a person answers for the system. The results get no more reliable.

---

## Question 14 (Single answer)

A Brindlewood Clinics app lets staff photograph a medicine label and ask: what is the dose on this label? It uses a deployed multimodal model.

**How should the app send the photo?**

- **Option A:** To Azure Speech first, then send the result to the model
- **Option B:** In the same request as the question, as an image input
- **Option C:** In a second request, after the model answers
- **Option D:** As the photo's file name inside the system prompt

**Correct answer:** Option B
**Objective:** `D2.3.1` — Interpret visual input in prompts by using a deployed multimodal model

**Why:**
- **Option B (Correct):** A multimodal model takes text and pictures together. One request carries the question and the image, so the model reads both at once.
- **Option A (Incorrect):** Azure Speech works with spoken audio, and a photo has no speech in it.
- **Option C (Incorrect):** The model answers from what one request carries. A photo sent later arrives after the answer it was needed for.
- **Option D (Incorrect):** A file name is only text, so the model never sees the picture behind it.

---

## Question 15 (Single answer)

Wheelhaven Bikes wants a camera at each station to find every bike in the picture and draw a box around each one.

**Which computer vision technique fits?**

- **Option A:** Image classification
- **Option B:** Semantic segmentation
- **Option C:** Object detection
- **Option D:** Optical character recognition

**Correct answer:** Option C
**Objective:** `D1.3.4` — Identify features and capabilities of computer vision and image-generation models

**Why:**
- **Option C (Correct):** Object detection finds each thing in a picture and where it is, and marks it with a bounding box.
- **Option A (Incorrect):** Image classification gives the whole picture one label, such as bikes. It can't say how many there are or where they stand.
- **Option B (Incorrect):** Semantic segmentation marks the exact shape of each thing, dot by dot. That is more than a box, so it does more work than this job asks.
- **Option D (Incorrect):** OCR finds letters and numbers in a picture, so it would find the bike numbers and miss the bikes.

---

## Question 16 (Single answer)

Vellacott Law receives hundreds of supplier invoices as PDF files. It wants the vendor, invoice number and total as fields, without designing its own list of fields.

**What should it use?**

- **Option A:** The prebuilt-invoice analyzer in Azure Content Understanding
- **Option B:** A custom analyzer with a schema written from scratch
- **Option C:** Azure Speech batch transcription
- **Option D:** Key phrase extraction in Azure Language

**Correct answer:** Option A
**Objective:** `D2.4.1` — Extract information from documents and forms by using Azure Content Understanding in Foundry Tools

**Why:**
- **Option A (Correct):** A prebuilt analyzer is one Microsoft made ready for a common document, and an invoice is one of them. Its fields already include the vendor, the number and the total.
- **Option B (Incorrect):** A custom analyzer is for your own list of fields. The firm doesn't want to design one, because the invoice fields already exist.
- **Option C (Incorrect):** Batch transcription writes down recorded audio, and invoices are documents.
- **Option D (Incorrect):** Key phrase extraction lists the main points of a text. It can't say which text is the total, so the fields stay empty.

---

## Question 17 (Single answer)

Kestrelbay Insurance uses a model to write claim summaries. Reviewers want the same claim to produce nearly the same summary every time.

**Which setting change helps most?**

- **Option A:** Raise the temperature
- **Option B:** Lower the temperature
- **Option C:** Raise max output tokens
- **Option D:** Raise the tokens per minute limit

**Correct answer:** Option B
**Objective:** `D1.2.3` — Identify appropriate model deployment options and configuration parameters

**Why:**
- **Option B (Correct):** Temperature sets how much chance the model uses when it picks the next token. Low gives steady answers, so the summaries vary less.
- **Option A (Incorrect):** A higher temperature gives more varied answers. That is the opposite of what the reviewers want.
- **Option C (Incorrect):** Max output tokens sets how long an answer may be. Length and variety are two different settings, so this changes nothing the reviewers asked for.
- **Option D (Incorrect):** Tokens per minute is how much work the deployment may handle in a minute. It changes capacity, so the answers stay as varied as before.

---

## Question 18 (Single answer)

Oakvarren School District runs a voice agent with Basic turn detection. Parents say it starts replying while they pause mid-sentence to find a student's ID.

**What should the district adjust first?**

- **Option A:** Choose a slower voice
- **Option B:** Add more interim responses
- **Option C:** Raise the temperature
- **Option D:** Increase the silence duration for turn detection

**Correct answer:** Option D
**Objective:** `D2.2.3` — Build a lightweight application by using Azure Speech in Foundry Tools

**Why:**
- **Option D (Correct):** Turn detection decides when the caller has finished. With Basic detection, a longer silence gives parents time to pause without being cut off.
- **Option A (Incorrect):** The voice changes how the reply sounds. It doesn't change when the agent starts talking.
- **Option B (Incorrect):** An interim response covers a wait while the agent works on an answer. It does nothing about replying too early.
- **Option C (Incorrect):** Temperature makes the words more or less varied. The problem is timing, so the wording is beside the point.

---

## Question 19 (Single answer)

The Corvale City Library scans old donation forms. Staff want each donor's name, the date and the amount stored in their own columns.

**What does the solution need beyond optical character recognition?**

- **Option A:** Image classification
- **Option B:** Speech recognition
- **Option C:** Field extraction that maps the text to named fields
- **Option D:** Translation

**Correct answer:** Option C
**Objective:** `D1.3.5` — Identify techniques to extract information from text, images, audio, and videos

**Why:**
- **Option C (Correct):** OCR finds the text and where it stands. Field extraction then decides which text is which value, so the name, date and amount land in their own columns.
- **Option A (Incorrect):** Image classification gives the whole scan one label, such as form. It reads no values.
- **Option B (Incorrect):** Speech recognition turns spoken audio into text, and a scanned form has no sound.
- **Option D (Incorrect):** Translation changes the language of the text. The values would still sit in one block, because nothing sorts them into fields.

---

## Question 20 (Choose two)

A developer writes a Python app that calls the Tidemark Museum agent, which was built in a Foundry project.

**Which two things does the app need? Choose two.**

- **Option A:** The project endpoint
- **Option B:** The API key of the model deployment
- **Option C:** A Microsoft Entra ID sign-in, such as DefaultAzureCredential
- **Option D:** The model endpoint of the deployment the agent uses

**Correct answer:** Option A and Option C
**Objective:** `D2.1.5` — Create a lightweight client application for an agent

**Why:**
- **Option A (Correct):** The agent lives in the project, so the app connects through the project endpoint, the web address of the whole project.
- **Option C (Correct):** A project can hold privileged resources, so it asks who you are through Entra ID. DefaultAzureCredential finds the sign-in already on the computer.
- **Option B (Incorrect):** A key can call a deployed model. An agent client connects to the project, which asks for an Entra ID sign-in, so the model's key fails there.
- **Option D (Incorrect):** A model endpoint reaches one model only. The agent's instructions and tools live in the project, so this endpoint skips them.

---

## Question 21 (Single answer)

Fennick Grocers wants its app to create new pictures for the weekly flyer from a short description of each offer.

**Which kind of model should it deploy?**

- **Option A:** A multimodal chat model that describes pictures
- **Option B:** Azure Content Understanding
- **Option C:** An image generation model, such as GPT-Image-1.5
- **Option D:** A small language model

**Correct answer:** Option C
**Objective:** `D2.3.2` — Create new visual outputs by using generative models

**Why:**
- **Option C (Correct):** An image generation model makes a new picture from a description in words, which is exactly what the flyer needs.
- **Option A (Incorrect):** A multimodal chat model takes pictures in and answers in words, so the flyer would get text about a picture it doesn't have.
- **Option B (Incorrect):** Content Understanding turns documents, pictures and recordings into fields. It reads content, so it makes no pictures.
- **Option D (Incorrect):** A small language model writes text, and the flyer needs a picture.

---

## Question 22 (Single answer)

Brindlewood Clinics uses a face photo to check each patient in at the front desk.

**Which practice supports privacy and security?**

- **Option A:** Tell patients the check-in uses AI
- **Option B:** Delete each photo once check-in is done, and limit who can view it
- **Option C:** Test the system on patients of every age
- **Option D:** Name a person who answers for check-in errors

**Correct answer:** Option B
**Objective:** `D1.1.3` — Describe considerations for privacy and security in an AI solution

**Why:**
- **Option B (Correct):** Privacy and security keeps personal data to what is needed and shows it only to those who need it. A photo kept after check-in serves nobody, so it goes.
- **Option A (Incorrect):** Telling patients is transparency. The photos would still be kept and seen.
- **Option C (Incorrect):** Testing across ages checks that no group is treated worse, which is fairness.
- **Option D (Incorrect):** A person who answers for errors is accountability. It protects no photo.

---

## Question 23 (Single answer)

A Vellacott Law app sends a contract to Content Understanding and reads the fields at once, before the analysis has finished. The fields are missing.

**What should the app do instead?**

- **Option A:** Send the contract again right away
- **Option B:** Switch to the Read analyzer
- **Option C:** Retrain the analyzer on the contract
- **Option D:** Wait for the analysis job to finish, then read the fields

**Correct answer:** Option D
**Objective:** `D2.4.4` — Build a lightweight application with information extraction capabilities by using Content Understanding

**Why:**
- **Option D (Correct):** Analysis runs as an asynchronous job: you get a job to check, and the result comes later. The SDK's poller asks until the job is done, so the fields are there when the app reads them.
- **Option A (Incorrect):** Sending it again starts a second job, and that job also needs time to finish.
- **Option B (Incorrect):** The Read analyzer returns only the text, with no fields. It also runs as a job, so the app would still have to wait.
- **Option C (Incorrect):** An analyzer doesn't retrain itself on what you send. The fields were missing because the job hadn't finished.

---

## Question 24 (Single answer)

Oakvarren School District wants summaries of board meeting minutes made only of sentences copied word for word from the minutes.

**Which kind of summarization is this?**

- **Option A:** Extractive summarization
- **Option B:** Abstractive summarization
- **Option C:** Sentiment analysis
- **Option D:** Entity detection

**Correct answer:** Option A
**Objective:** `D1.3.2` — Describe common text analysis techniques, including keyword extraction, entity detection, sentiment analysis, and summarization

**Why:**
- **Option A (Correct):** Extractive summarization picks the most important sentences of the text and keeps them as they are, so every word comes from the minutes.
- **Option B (Incorrect):** Abstractive summarization writes new sentences, as a person would. The district wants no new wording.
- **Option C (Incorrect):** Sentiment analysis says how a text sounds, and it produces no summary.
- **Option D (Incorrect):** Entity detection lists the names in a text. A list of names leaves out what was decided, so it makes a poor summary.

---

## Question 25 (Single answer)

Kestrelbay Insurance's policy agent sometimes invents coverage limits when the retrieved policy text doesn't mention them.

**Which instruction best reduces this?**

- **Option A:** Be as creative and helpful as possible
- **Option B:** Answer in no more than three sentences
- **Option C:** Answer only from the retrieved policy text, cite it, and say so when the answer isn't there
- **Option D:** Always include a number in the answer

**Correct answer:** Option C
**Objective:** `D2.1.1` — Create effective system and user prompts for generative AI models

**Why:**
- **Option C (Correct):** A grounded answer rests on the facts handed over with the question. Telling the agent to cite them and admit gaps stops it filling holes with guesses.
- **Option A (Incorrect):** Asking for creativity invites the agent to fill gaps, which is how invented limits appear.
- **Option B (Incorrect):** A short answer can still be invented, because length was never the problem.
- **Option D (Incorrect):** Demanding a number forces a guess whenever the policy has none.

---

## Question 26 (Single answer)

The Corvale City Library catalog finds a book about automobile repair when a visitor searches for fixing cars.

**What makes this possible?**

- **Option A:** Keyword search on the exact words
- **Option B:** Embeddings: texts with similar meanings get lists of numbers that are close together
- **Option C:** A higher temperature
- **Option D:** Optical character recognition

**Correct answer:** Option B
**Objective:** `D1.2.1` — Describe how generative AI models work

**Why:**
- **Option B (Correct):** An embedding is a list of numbers that stands for meaning. Fixing cars and automobile repair mean nearly the same, so their lists sit close together.
- **Option A (Incorrect):** Keyword search finds the same words, and these two phrases share none.
- **Option C (Incorrect):** Temperature changes how varied a model's answers are. A search picks nothing by chance, so temperature plays no part.
- **Option D (Incorrect):** OCR reads letters off a picture, and the visitor typed the search.

---

## Question 27 (Single answer)

Tidemark Museum builds a voice guide: visitors speak a question and hear the answer. The team picks a model that takes audio in and gives audio out directly.

**What does this model remove, compared with a text-based model?**

- **Option A:** The need for instructions
- **Option B:** The need for a microphone
- **Option C:** The need to deploy the model
- **Option D:** Separate speech recognition and speech synthesis steps around the model

**Correct answer:** Option D
**Objective:** `D2.2.2` — Respond to spoken prompts by using a deployed multimodal model

**Why:**
- **Option D (Correct):** A native speech-to-speech model works on the audio directly. A text-based model needs speech turned into text first, and its answer turned back into speech.
- **Option A (Incorrect):** Every agent still needs instructions that say its role and its limits.
- **Option B (Incorrect):** The visitor still speaks, so a microphone is still needed.
- **Option C (Incorrect):** Any model must be deployed before it can answer, so the guide still needs a deployment.

---

## Question 28 (Single answer)

Fennick Grocers' website chat is run by AI, but shoppers think they are writing to a member of staff.

**Which principle should the store address?**

- **Option A:** Transparency
- **Option B:** Accountability
- **Option C:** Fairness
- **Option D:** Privacy and security

**Correct answer:** Option A
**Objective:** `D1.1.5` — Describe considerations for transparency in an AI solution

**Why:**
- **Option A (Correct):** Transparency means people are told they deal with AI, what it does and what it can't do. Nobody told these shoppers, so they can't judge its answers.
- **Option B (Incorrect):** Accountability asks who answers for the system. The gap here is that the shoppers were never told.
- **Option C (Incorrect):** Fairness asks whether a group is treated worse, and every shopper gets the same chat.
- **Option D (Incorrect):** Privacy and security is about personal data being kept and protected. No data was exposed here.

---

## Question 29 (Single answer)

Kestrelbay Insurance records claim calls. For each call it wants the transcript plus the caller's name, a summary and the callback number as fields.

**Which service fits best?**

- **Option A:** Azure Speech speech to text
- **Option B:** Azure Language sentiment analysis
- **Option C:** Azure Content Understanding with an audio analyzer
- **Option D:** An image generation model

**Correct answer:** Option C
**Objective:** `D2.4.3` — Extract information from audio and video by using Content Understanding

**Why:**
- **Option C (Correct):** Content Understanding turns a recording into its transcript and named fields, such as the caller and the callback number.
- **Option A (Incorrect):** Speech to text gives the words only, so the name, summary and number would still need another step.
- **Option B (Incorrect):** Sentiment analysis says whether the caller sounded positive or negative, and it returns no fields.
- **Option D (Incorrect):** An image generation model makes pictures from words. The calls are audio.

---

## Question 30 (Choose two)

Wheelhaven Bikes is reviewing four ideas for AI.

**Which two ideas are computer vision workloads? Choose two.**

- **Option A:** Find the damage a rider describes in a written complaint
- **Option B:** Count the bikes at a station from a camera photo
- **Option C:** Turn a rider's voicemail into text
- **Option D:** Check a photo of a returned bike for a missing wheel

**Correct answer:** Option B and Option D
**Objective:** `D1.3.1` — Identify scenarios for common AI workloads, including generative and agentic AI, text analysis, speech, computer vision, and information extraction

**Why:**
- **Option B (Correct):** Counting bikes in a photo is computer vision, because it says what is in a picture.
- **Option D (Correct):** Spotting a missing wheel in a photo is computer vision too, so this is the second answer.
- **Option A (Incorrect):** A written complaint is text, so pulling facts out of it is text analysis.
- **Option C (Incorrect):** Turning a voicemail into text is speech recognition, because the input is audio.

---

## Question 31 (Single answer)

An AI tool at Oakvarren School District flags essays as copied. A student is flagged by mistake, and nobody can say who decides the appeal.

**Which principle is missing?**

- **Option A:** Transparency
- **Option B:** Accountability
- **Option C:** Inclusiveness
- **Option D:** Reliability and safety

**Correct answer:** Option B
**Objective:** `D1.1.6` — Describe considerations for accountability in an AI solution

**Why:**
- **Option B (Correct):** Accountability means people, never the AI, answer for what the system does, with clear rules for who decides. Here nobody does.
- **Option A (Incorrect):** Transparency asks whether people were told about the AI. The gap here is who answers for it.
- **Option C (Incorrect):** Inclusiveness asks whether someone can't use the system at all, and this student could use it.
- **Option D (Incorrect):** The wrong flag is a reliability problem, and an AI will be wrong sometimes. What is missing is a person who answers for the mistake.

---

## Question 32 (Single answer)

At lunchtime, when many shoppers chat at once, Fennick Grocers' model deployment starts refusing requests. The errors say a rate limit was passed.

**Which change addresses this?**

- **Option A:** Raise max output tokens
- **Option B:** Lower the temperature
- **Option C:** Raise the deployment's tokens per minute limit
- **Option D:** Write a longer system prompt

**Correct answer:** Option C
**Objective:** `D2.1.2` — Deploy a model and interact with it in the Foundry portal

**Why:**
- **Option C (Correct):** Tokens per minute is how many tokens a deployment may handle in one minute. A higher limit means fewer requests are throttled at busy times.
- **Option A (Incorrect):** Longer answers use more tokens per minute, so raising max output tokens makes the throttling worse.
- **Option B (Incorrect):** Temperature changes how varied answers are. It uses no fewer tokens, so the limit is passed just the same.
- **Option D (Incorrect):** The system prompt is sent with every request, so a longer one uses more tokens and adds to the problem.

---

## Question 33 (Choose two)

A developer at the Corvale City Library deploys a model in Foundry.

**Which two settings are chosen for the deployment itself? Choose two.**

- **Option A:** The model version
- **Option B:** The temperature of each answer
- **Option C:** The user prompt
- **Option D:** The tokens per minute limit

**Correct answer:** Option A and Option D
**Objective:** `D1.2.3` — Identify appropriate model deployment options and configuration parameters

**Why:**
- **Option A (Correct):** The model version is the exact release the deployment runs, so it is chosen when you deploy.
- **Option D (Correct):** Tokens per minute is the deployment's own limit, set when you deploy and changed on the deployment.
- **Option B (Incorrect):** Temperature is a parameter sent with a question, so it can change from one request to the next.
- **Option C (Incorrect):** The user prompt is what the person asks each time. It belongs to the request.

---

## Question 34 (Single answer)

A rider asks the Wheelhaven chat app: how much is a day pass? Then: and for a week? The app sends only the newest question, so the model can't tell what the week refers to.

**What should the app send with each new question?**

- **Option A:** A higher max output tokens value
- **Option B:** The API key a second time
- **Option C:** A different deployment name
- **Option D:** The earlier questions and answers of the chat

**Correct answer:** Option D
**Objective:** `D2.1.3` — Create a lightweight chat client application by using the Foundry SDK

**Why:**
- **Option D (Correct):** The model remembers nothing between requests. Conversation history is the earlier questions and answers, sent again so the model can use them.
- **Option A (Incorrect):** More output tokens allow a longer answer. The model still wouldn't know what the rider asked before.
- **Option B (Incorrect):** The key only proves the request is yours, so it carries nothing of the chat.
- **Option C (Incorrect):** The deployment name picks which deployed model answers. Any model needs the history to follow the chat.

---

## Question 35 (Single answer)

Vellacott Law's agent must answer staff questions from the firm's internal policy documents, which change every month, and show where each answer came from.

**What should the firm connect to the agent?**

- **Option A:** A model retrained on the policies every month
- **Option B:** A Foundry IQ knowledge base over the policy documents
- **Option C:** Web search
- **Option D:** Code Interpreter

**Correct answer:** Option B
**Objective:** `D2.1.4` — Create and test a single-agent solution in the Foundry portal

**Why:**
- **Option B (Correct):** A knowledge base lets the agent search the firm's own documents and cite them. When a policy changes, the documents change, so the model can stay as it is.
- **Option A (Incorrect):** Retraining changes the model itself every month. Grounding hands over the facts with the question, which means no retraining is needed.
- **Option C (Incorrect):** Web search brings public pages, and the firm's internal policies aren't on the public web.
- **Option D (Incorrect):** Code Interpreter writes and runs small programs. It searches no documents.

---

## Question 36 (Single answer)

Brindlewood Clinics built an agent in its Foundry project. The clinic's website team must call the agent without being given access to the project.

**What should the clinic do?**

- **Option A:** Publish the agent
- **Option B:** Share the project's API key with the website team
- **Option C:** Save a new agent version
- **Option D:** Copy the agent's instructions into the website code

**Correct answer:** Option A
**Objective:** `D2.1.5` — Create a lightweight client application for an agent

**Why:**
- **Option A (Correct):** Publishing gives the agent a stable endpoint that apps can call, without exposing the Foundry project behind it.
- **Option B (Incorrect):** A key is a text that works for anyone who holds it. Handing it over opens the project to the website team, which is exactly what the clinic must avoid.
- **Option C (Incorrect):** A version is a saved state you can go back to, so it gives no outside team a way in.
- **Option D (Incorrect):** The instructions are only part of the agent. Its model and tools stay in the project, so the website would get no agent.

---

## Question 37 (Single answer)

The Corvale City Library receives feedback in many languages. An app routes each message by its language and holds back results the service isn't sure of.

**What does Azure Language's language detection return for each message?**

- **Option A:** A translation of the message into English
- **Option B:** The sentiment of the message
- **Option C:** A summary of the message
- **Option D:** The language, its two-letter code and a confidence score

**Correct answer:** Option D
**Objective:** `D2.2.1` — Build a lightweight application that includes text analysis

**Why:**
- **Option D (Correct):** Language detection returns the language, its two-letter code, and a confidence score between zero and one. The score lets the app hold back results it isn't sure of.
- **Option A (Incorrect):** Detecting a language translates nothing, so the text stays as it was written.
- **Option B (Incorrect):** Sentiment is a separate analysis: positive, negative or neutral.
- **Option C (Incorrect):** Summarization is a separate job that shortens text. Language detection only names the language.

---

## Question 38 (Single answer)

Kestrelbay Insurance wants its own app to turn voicemail files into text automatically, without anyone working in the Foundry portal.

**What should the developer use?**

- **Option A:** The Azure Speech playground in the Foundry portal
- **Option B:** The Azure Speech speech-to-text SDK
- **Option C:** The Azure Speech text to speech SDK
- **Option D:** Azure Language key phrase extraction

**Correct answer:** Option B
**Objective:** `D2.2.3` — Build a lightweight application by using Azure Speech in Foundry Tools

**Why:**
- **Option B (Correct):** The speech-to-text SDK puts speech recognition into the app's own code. It sends the audio and gets the text back, so nobody has to work in the portal.
- **Option A (Incorrect):** The playground is for trying the service by hand, so nothing runs from it automatically.
- **Option C (Incorrect):** Text to speech goes the other way: text in, audio out.
- **Option D (Incorrect):** Key phrase extraction works on text that already exists. It can't hear a voicemail.

---

## Question 39 (Single answer)

A Fennick Grocers app sends shelf photos from the store's own computers to a multimodal model. The photos have no public web address.

**How can the app include a photo in the request?**

- **Option A:** As the photo's file path on the store computer
- **Option B:** In a separate request to Azure Speech
- **Option C:** As Base64-encoded image data
- **Option D:** In the deployment name

**Correct answer:** Option C
**Objective:** `D2.3.1` — Interpret visual input in prompts by using a deployed multimodal model

**Why:**
- **Option C (Correct):** Base64 writes a file as plain text, so the photo can travel inside the request. A web address would work only if the photo had one.
- **Option A (Incorrect):** A file path points to a folder on the store's own computer, and the model in Azure can't open it.
- **Option B (Incorrect):** Azure Speech works with spoken audio, and a photo has no speech.
- **Option D (Incorrect):** The deployment name only picks which model answers, so it carries no picture.

---

## Question 40 (Single answer)

Tidemark Museum's app asks Sora 2 for a short video for an exhibition trailer. The request comes back with only a video ID.

**What should the app do next?**

- **Option A:** Check the job's status until it is complete, then download the video
- **Option B:** Send the same request again until a video comes back
- **Option C:** Lower the temperature so the video arrives faster
- **Option D:** Switch to an image generation model

**Correct answer:** Option A
**Objective:** `D2.3.2` — Create new visual outputs by using generative models

**Why:**
- **Option A (Correct):** Video generation takes minutes, so it runs as an asynchronous job. You get a job to check, then you download the video once it's done.
- **Option B (Incorrect):** Sending it again starts a new job each time. The first job only needed time.
- **Option C (Incorrect):** Temperature doesn't speed up a job. A video takes minutes because it is heavy work.
- **Option D (Incorrect):** An image model makes still pictures, and the trailer needs a video.

---

## Question 41 (Choose two)

A developer builds a Wheelhaven app that sends a damage photo and a question to a deployed vision-enabled model with the OpenAI Python library.

**Which two values must the app have? Choose two.**

- **Option A:** The name of a Foundry IQ knowledge base
- **Option B:** The endpoint of the Foundry resource
- **Option C:** The deployment name of the model
- **Option D:** The ID of a prebuilt analyzer

**Correct answer:** Option B and Option C
**Objective:** `D2.3.3` — Build a lightweight application that includes vision capabilities

**Why:**
- **Option B (Correct):** The endpoint is the web address where the model waits, so every request goes there, signed with a key or with Entra ID.
- **Option C (Correct):** The deployment name says which deployed model answers, and it's the name you chose.
- **Option A (Incorrect):** A knowledge base is for agents that search documents. A question about a photo needs no document search.
- **Option D (Incorrect):** A prebuilt analyzer belongs to Content Understanding, and this app asks a vision model a question.

---

## Question 42 (Single answer)

Oakvarren School District wants to read field trip permission forms that it designed itself: the student's name, the trip, and whether a parent signed.

**What should the district set up in Azure Content Understanding?**

- **Option A:** The prebuilt-invoice analyzer
- **Option B:** The Read analyzer
- **Option C:** A higher confidence score
- **Option D:** A custom analyzer with a schema of those fields

**Correct answer:** Option D
**Objective:** `D2.4.1` — Extract information from documents and forms by using Azure Content Understanding in Foundry Tools

**Why:**
- **Option D (Correct):** A custom analyzer uses your own schema, the list of fields you want, each with a name. The district's own form needs its own fields, so it needs its own analyzer.
- **Option A (Incorrect):** The invoice analyzer returns Microsoft's invoice fields, like the vendor and the total. A permission form has none of them.
- **Option B (Incorrect):** The Read analyzer returns the raw text with no fields, so nobody learns which text is the student's name.
- **Option C (Incorrect):** A confidence score is something the service returns about a result. Raising it finds no fields, because it is no setting at all.

---

## Question 43 (Single answer)

Tidemark Museum photographs each gallery once an hour. It wants the number of visitors and whether any display case is open, returned as fields in JSON.

**Which approach fits best?**

- **Option A:** An image generation model
- **Option B:** Content Understanding with a schema for those fields
- **Option C:** Image classification
- **Option D:** Azure Speech

**Correct answer:** Option B
**Objective:** `D2.4.2` — Extract information from images by using Content Understanding

**Why:**
- **Option B (Correct):** Content Understanding applies a schema to an image and returns named values, such as a count, in JSON. Named values are what the museum asked for.
- **Option A (Incorrect):** An image generation model makes new pictures, and these photos need reading.
- **Option C (Incorrect):** Image classification gives a picture one label, so it returns no count and no fields.
- **Option D (Incorrect):** Azure Speech handles audio, and the input is a photo.

---

## Question 44 (Single answer)

A Brindlewood Clinics app reads patient insurance numbers from scanned forms with Content Understanding. A wrong number delays a claim by weeks.

**How should the app use each field's confidence score?**

- **Option A:** Ignore it, because extracted values are always correct
- **Option B:** Use it to decide the field's name
- **Option C:** Send fields below a set confidence to a person to check
- **Option D:** Raise it by sending the form twice

**Correct answer:** Option C
**Objective:** `D2.4.4` — Build a lightweight application with information extraction capabilities by using Content Understanding

**Why:**
- **Option C (Correct):** A confidence score says how sure the service is of a result. Below a threshold, a person checks the value before the claim goes out, because a wrong number is costly.
- **Option A (Incorrect):** A value the machine read can still be wrong. A scan can be smudged, and the score is there to warn you.
- **Option B (Incorrect):** The schema names the fields. The score only says how sure the reading is.
- **Option D (Incorrect):** Sending the same form again gives the same doubtful reading, because the scan is no clearer the second time.

---

## Question 45 (Single answer)

Vellacott Law must choose a model from the Foundry catalog that can read scanned contract pages as pictures and answer questions about them.

**What should the firm look for first?**

- **Option A:** The highest benchmark score for text tasks
- **Option B:** The newest model in the catalog
- **Option C:** A small language model
- **Option D:** A multimodal model that takes images as input

**Correct answer:** Option D
**Objective:** `D1.2.2` — Identify an appropriate AI model, based on capabilities

**Why:**
- **Option D (Correct):** A multimodal model takes in more than text, such as pictures. Without image input, a model can't read the pages at all.
- **Option A (Incorrect):** A benchmark score compares models on a test. A top score on text says nothing about reading pictures.
- **Option B (Incorrect):** The newest model is no guarantee of the right one. The deciding feature is what the model can take in.
- **Option C (Incorrect):** A small language model is faster and cheaper, and it reads text only, so the scanned pages would stay unread.

---
