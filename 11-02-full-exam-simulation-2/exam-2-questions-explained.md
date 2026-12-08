# Exam AI-901: Practice Exam 2 — All 45 Questions Explained

45 brand-new scenario-based practice questions for **Exam AI-901: Microsoft Azure AI Fundamentals** (37 single-answer and 8 choose-two: Q08, Q20, Q29, Q30, Q31, Q36, Q40, Q43), covering every official exam objective across Domain 1 (19 questions) and Domain 2 (26 questions).

Use this guide together with `exam-2-simulator.html` (offline interactive simulator) and `objective-checklist.md` (two-exam objective map).

---

## Question 1 (`D1.3.1`)

Greenhollow Farm Co-operative is reviewing four ideas for AI.

**Which idea is an information extraction workload?**

- **Option A:** Write a monthly newsletter about the harvest
- **Option B:** Spot the bruised apples in a photo of a crate
- **Option C:** Read the farm name, date and weight from photos of paper delivery slips into a table
- **Option D:** Answer members' spoken questions with a spoken reply

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Writing a newsletter makes new content, so it's generative AI. Nothing is pulled out of a document.
- **Option B (Incorrect):** Finding bruised apples is computer vision: it says what is in the picture. It returns no named values, such as a date or a weight.
- **Option C (Correct):** Information extraction turns a document into named values. So the farm, the date and the weight on each slip become fields in the table.
- **Option D (Incorrect):** A spoken question and a spoken answer are speech work: speech recognition first, then speech synthesis.

---

## Question 2 (`D1.1.1`)

Hartwell University's admissions office uses an AI system to score applications. Staff worry that applicants from some backgrounds get lower scores for the same grades.

**Which practice best supports fairness?**

- **Option A:** Tell every applicant that AI helps score applications
- **Option B:** Encrypt the stored applications and limit who can open them
- **Option C:** Make the application form work with screen readers
- **Option D:** Test the scores across groups of applicants, and score only on criteria that matter for study

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Telling applicants about AI is transparency. It's honest, yet the scores stay just as slanted.
- **Option B (Incorrect):** Encryption and limited access protect personal data, which is privacy and security. The scores themselves don't change.
- **Option C (Incorrect):** A form that works with screen readers lets more people apply, which is inclusiveness. The worry here is about the scores, so this misses it.
- **Option D (Correct):** Fairness means no group is treated worse than another. Testing across groups shows a slant, and scoring only on study criteria keeps background out of the score.

---

## Question 3 (`D2.1.1`)

An editor at the Northgate Courier types: Write about the flood. The model returns a long, general essay about floods everywhere.

**Which prompt would work best instead?**

- **Option A:** Write about the flood, and make it better
- **Option B:** Summarize the attached flood report in three sentences for our readers, then list the closed roads
- **Option C:** You are a creative writer. Write anything you like about floods
- **Option D:** Write about the flood again, with a higher temperature

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Make it better adds no detail, so the model still has to guess what the editor wants.
- **Option B (Correct):** A good prompt is clear and specific, with context and the shape of the answer. This one names the source, the readers, the length and a list for the roads.
- **Option C (Incorrect):** A creative role with no topic, reader or length invites an even wider answer.
- **Option D (Incorrect):** Temperature sets how varied the answer is. It gives the model no facts and no shape, so the essay stays general.

---

## Question 4 (`D1.2.1`)

Silverbrook Water's assistant reads the message: The river has risen over its bank near the pump station.

**Which part of a language model uses the word river to work out what bank means here?**

- **Option A:** Tokenization
- **Option B:** Temperature
- **Option C:** Attention
- **Option D:** Max output tokens

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Tokenization only cuts the text into tokens. It says nothing about what one token means next to another.
- **Option B (Incorrect):** Temperature sets how much chance the model uses when it picks the next token. It plays no part in reading the message.
- **Option C (Correct):** Attention lets each token look back at the earlier tokens and give each a weight. River gets a high weight, so bank is read as the edge of a river.
- **Option D (Incorrect):** Max output tokens stops the answer after a set number of tokens. It decides length, so it can't settle a meaning.

---

## Question 5 (`D2.4.1`)

The Quayline Logistics warehouse scans delivery notes. Staff want the text of each note together with its paragraphs and tables, as they're laid out on the page. They need no named fields.

**Which Content Understanding analyzer fits best?**

- **Option A:** The Layout analyzer
- **Option B:** The Read analyzer
- **Option C:** The Receipt analyzer
- **Option D:** A custom analyzer with a schema of fields

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** Layout reads the text and also keeps its structure, such as paragraphs and tables. That's exactly the shape the staff asked for.
- **Option B (Incorrect):** Read pulls out the raw text only, so the paragraphs and tables would be lost.
- **Option C (Incorrect):** Receipt maps the text of a receipt to named fields, such as the total. The staff want the page's structure, and they need no fields.
- **Option D (Incorrect):** A custom analyzer returns the fields of your own schema. Here no fields are wanted, so a schema is work for nothing.

---

## Question 6 (`D1.1.5`)

Ashcombe Bank uses an AI system to help decide on loan applications at its branches.

**Which action best supports transparency?**

- **Option A:** Name a manager who answers for every loan decision
- **Option B:** Tell applicants that AI helps decide, and describe the kind of data it learned from
- **Option C:** Check that applicants from every town are approved at similar rates for similar finances
- **Option D:** Store each application only as long as the law requires

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** A manager who answers for decisions is accountability. Someone is responsible, yet applicants still don't know that AI is involved.
- **Option B (Correct):** Transparency means people are told that they deal with AI, what it does and what it can't do. So the bank says that AI helps, and what it learned from, without giving away confidential data.
- **Option C (Incorrect):** Comparing approval rates across towns checks for a slant, which is fairness.
- **Option D (Incorrect):** Keeping data only as long as needed protects personal data, which is privacy and security.

---

## Question 7 (`D2.1.4`)

Greenhollow's agent receives a spreadsheet file with each member farm's harvest. Members ask it for the total for each crop, and a chart.

**Which tool should the co-operative add to the agent?**

- **Option A:** Web search
- **Option B:** A knowledge base of farming guides
- **Option C:** A higher max output tokens setting
- **Option D:** Code Interpreter

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Web search brings public pages. The harvest figures are in the members' own file, so the web can't add them up.
- **Option B (Incorrect):** A knowledge base lets the agent search documents and cite them. Searching guides adds up nothing.
- **Option C (Incorrect):** Max output tokens only sets how long an answer may be. A longer answer is still a guess at the totals.
- **Option D (Correct):** Code Interpreter writes and runs small programs, so it can add up the numbers in the file and draw the chart.

---

## Question 8 (`D1.3.2`) *(Choose two)*

Larkspur Hotels collects guest reviews. For each review, it wants to know whether the guest sounds pleased or unhappy, and which staff members are named.

**Which two techniques should it use? Choose two.**

- **Option A:** Key phrase extraction
- **Option B:** Sentiment analysis
- **Option C:** Language detection
- **Option D:** Entity detection

**Correct answer:** Option B and Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Key phrase extraction finds the main points of a review. It tells what the stay was about, yet it gives no feeling, and listing every name is the job of entity detection.
- **Option B (Correct):** Sentiment analysis decides whether a text sounds positive, negative or neutral. That answers how the guest feels.
- **Option C (Incorrect):** Language detection says which language a review is written in. It gives no feeling and no names.
- **Option D (Correct):** Entity detection finds the names in a text, such as people, places and dates. That gives the staff members who are named.

---

## Question 9 (`D2.2.3`)

Ashcombe Bank's voice agent looks up branch opening hours with a tool. While the tool runs, callers hear several seconds of silence, and some hang up.

**Which setting should the bank turn on?**

- **Option A:** Interim responses
- **Option B:** A longer silence duration for turn detection
- **Option C:** A different voice
- **Option D:** A higher temperature

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** An interim response is a short spoken filler, such as one moment while I check. It covers the wait, so callers know the agent is still working.
- **Option B (Incorrect):** Silence duration is how long the agent waits before it decides the caller has finished. A longer wait adds even more silence to the call.
- **Option C (Incorrect):** A voice changes how the answer sounds. The silence comes from the tool's wait, so a new voice leaves it in place.
- **Option D (Incorrect):** Temperature sets how varied the answers are. It does nothing about a pause while a tool runs.

---

## Question 10 (`D1.2.3`)

The Northgate Courier's assistant drafts replies to readers. The finance team wants to cap how many tokens each reply may use, so that no single reply runs up the cost.

**Which setting should the team change?**

- **Option A:** Temperature
- **Option B:** Tokens per minute
- **Option C:** Model version
- **Option D:** Max output tokens

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Temperature sets how much chance the model uses when it picks the next token. It changes how varied a reply is, so a reply can still run long.
- **Option B (Incorrect):** Tokens per minute is how much work the whole deployment may handle in a minute. It limits capacity across all replies, so one reply can still be as long as before.
- **Option C (Incorrect):** The model version is the exact release that the deployment runs. Changing it sets no limit on length.
- **Option D (Correct):** Max output tokens stops the answer after a set number of tokens. That caps each reply, and with it the cost of each reply.

---

## Question 11 (`D2.1.3`)

A developer at Hartwell University writes a Python chat app with the Responses API. Every answer must follow the admissions office's rules: be brief, and never promise a place.

**Where should the app put these rules in each request?**

- **Option A:** In the deployment name
- **Option B:** In a message with the system role, ahead of the user's message
- **Option C:** In a second request, sent after the answer arrives
- **Option D:** In the API key

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** The deployment name only says which deployed model should answer. It carries no rules.
- **Option B (Correct):** The system prompt tells the model which rules to follow, and it is sent ahead of every question. In code, that's a message with the system role, placed before the user's message.
- **Option C (Incorrect):** Rules sent after the answer come too late, because the model has already written it.
- **Option D (Incorrect):** The API key proves that the request is yours. The model never reads it as an instruction.

---

## Question 12 (`D1.3.4`)

Greenhollow's drone photographs each field. The co-operative wants the exact area covered by weeds, marked dot by dot, to work out how much spray each field needs.

**Which computer vision technique fits?**

- **Option A:** Image classification
- **Option B:** Object detection
- **Option C:** Optical character recognition
- **Option D:** Semantic segmentation

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Image classification gives the whole photo one label, such as weeds. It can't say how much of the field they cover.
- **Option B (Incorrect):** Object detection draws a box around each thing it finds. A box around a patch of weeds also holds crop and soil, so the area comes out too large.
- **Option C (Incorrect):** Optical character recognition finds letters and numbers in a picture. A field has no text to read.
- **Option D (Correct):** Semantic segmentation marks, dot by dot, which part of the picture belongs to which thing. That gives the exact area of the weeds.

---

## Question 13 (`D2.4.4`)

A Quayline developer calls Content Understanding from Python to read supplier invoices with Microsoft's ready-made invoice analyzer.

**Which value tells the service which analyzer to run?**

- **Option A:** The model's deployment name
- **Option B:** The name of the project's agent
- **Option C:** The analyzer ID, prebuilt-invoice
- **Option D:** The resource group name

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** A deployment name says which deployed model should answer a chat request. Content Understanding asks for an analyzer.
- **Option B (Incorrect):** An agent's name picks an agent in a Foundry project. An analyzer is a different thing, with an ID of its own.
- **Option C (Correct):** Each analyzer has an ID, and the code passes it when it starts the analysis. Microsoft's ready-made invoice analyzer is prebuilt-invoice.
- **Option D (Incorrect):** A resource group is a named box that holds Azure resources. The service never uses it to pick an analyzer.

---

## Question 14 (`D1.1.4`)

Pellingham Playhouse's AI booking assistant shows the seating plan only as a picture with no text. Visitors who use a screen reader can't choose a seat at all.

**Which responsible AI principle does this fail?**

- **Option A:** Fairness
- **Option B:** Inclusiveness
- **Option C:** Transparency
- **Option D:** Reliability and safety

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Fairness asks whether a group is treated worse, for example with worse seats or prices. Here these visitors can't book at all, so the question is who can use it.
- **Option B (Correct):** Inclusiveness means a system works for everyone, also for people who can't see well. Some visitors can't use this assistant at all.
- **Option C (Incorrect):** Transparency means telling people that they deal with AI. Telling them changes nothing, because they still can't choose a seat.
- **Option D (Incorrect):** The assistant works as built and gives no wrong result. The problem is who can use it, which is inclusiveness.

---

## Question 15 (`D2.2.2`)

Silverbrook Water's voice agent uses a native speech-to-speech model. A tester reads only the written transcripts of the test calls and finds no problems. Callers still say the agent is hard to follow.

**Why isn't the transcript enough to judge the calls?**

- **Option A:** The model works on the audio directly, and its transcript is a separate output
- **Option B:** The model answered from the transcript, so the transcript is the whole story
- **Option C:** A speech-to-speech model makes no transcript at all
- **Option D:** The transcript already shows the pace and the pauses of each reply

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** A native speech-to-speech model takes the spoken question in and gives the spoken answer out directly. The transcript is written alongside, so a reply that is too long or too fast only shows when you listen.
- **Option B (Incorrect):** That's how a text-based model works: speech recognition first, then an answer from the text. This model answers from the audio itself.
- **Option C (Incorrect):** The tester read transcripts of these very calls, so the model does make one. It just leaves out how the reply sounded.
- **Option D (Incorrect):** A transcript holds the words. Pace and pauses live only in the audio, so they have to be heard.

---

## Question 16 (`D1.2.2`)

The Northgate Courier wants an assistant that drafts long analysis pieces on any subject, from city budgets to sport, with careful reasoning. Quality matters more than cost.

**Which kind of model fits best?**

- **Option A:** A small language model
- **Option B:** An embedding model
- **Option C:** A large language model
- **Option D:** An image generation model

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** A small language model is faster and cheaper, and good enough for simpler, focused jobs. Long reasoning on any subject asks for more.
- **Option B (Incorrect):** An embedding model turns text into lists of numbers that stand for its meaning. It's used to compare texts, so it writes no articles.
- **Option C (Correct):** A large language model brings breadth and reasoning across many subjects. It costs more to use, and here quality comes first.
- **Option D (Incorrect):** An image generation model makes pictures from words, and the paper needs written pieces.

---

## Question 17 (`D2.1.2`)

A Quayline developer tests a deployed model in the playground. After a long test chat, the developer changes the Instructions and wants the next answer to ignore every earlier message.

**What should the developer do?**

- **Option A:** Raise the deployment's tokens per minute limit
- **Option B:** Lower the temperature
- **Option C:** Delete the Foundry project
- **Option D:** Start a new chat in the playground

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Tokens per minute is how much work the deployment may handle in a minute. It changes capacity, and the earlier messages are still sent.
- **Option B (Incorrect):** Temperature sets how varied the answers are. The earlier messages are still sent with the next question.
- **Option C (Incorrect):** Deleting the project removes the deployment and everything else in it. That's far more than clearing one chat, so the test would start again from nothing.
- **Option D (Correct):** The playground sends the conversation history again with each new question. A new chat clears that history, so the next answer starts from the new instructions alone.

---

## Question 18 (`D1.1.2`)

Greenhollow uses a field robot with a camera that sprays the weeds it finds. Now and then it mistakes a young crop plant for a weed.

**Which practice best supports reliability and safety?**

- **Option A:** Spray only when the robot's confidence is above a set threshold
- **Option B:** Publish a page that explains how the robot was trained
- **Option C:** Delete the camera images at the end of each day
- **Option D:** Name a farm manager who answers for the robot's mistakes

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** An AI system can be wrong, so it must not cause harm when it is. Acting only above a confidence threshold means an unsure plant is left alone.
- **Option B (Incorrect):** Explaining how the robot was trained is transparency. The robot would still spray young crops.
- **Option C (Incorrect):** Deleting images protects data, which is privacy and security. It does nothing about a wrong spray.
- **Option D (Incorrect):** Naming a person who answers for mistakes is accountability. That matters, yet the crop is still sprayed by mistake.

---

## Question 19 (`D2.3.2`)

The Northgate Courier's app asks a deployed image generation model for an illustration. The picture comes back inside the response as Base64 text.

**What must the app do to save the picture as an image file?**

- **Option A:** Send the text to optical character recognition
- **Option B:** Turn the Base64 text back into image data, then write it to a file
- **Option C:** Check the job's status until it is complete
- **Option D:** Ask the model again for a web address

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Optical character recognition finds letters in a picture. Base64 is the picture written as text, so there's nothing to read.
- **Option B (Correct):** Base64 writes a file as plain text, so that it can travel inside a request or a response. Turned back into image data and written to a file, it's the picture again.
- **Option C (Incorrect):** Checking a job's status is for work that the service finishes later, such as a video. Here the picture is already in the response.
- **Option D (Incorrect):** Asking again makes a new picture and costs another request. The picture the app holds is already complete.

---

## Question 20 (`D2.1.4`) *(Choose two)*

Larkspur Hotels is planning four tools for its guest agent.

**Which two are action tools? Choose two.**

- **Option A:** Search the hotel's policy documents
- **Option B:** Look up today's weather on the web
- **Option C:** Book a table at the hotel restaurant
- **Option D:** Send the guest a confirmation email

**Correct answer:** Option C and Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Searching documents brings information to the agent, which makes it a knowledge tool.
- **Option B (Incorrect):** A web search brings information too, so it's a knowledge tool.
- **Option C (Correct):** Booking a table changes something in the world, so it's an action tool.
- **Option D (Correct):** Sending an email does something on the guest's behalf, which makes it an action tool.

---

## Question 21 (`D1.3.5`)

Quayline's delivery notes come from many suppliers. The same kind of six-digit number can be an order number on one note and a phone number on another.

**Besides the text itself, what does field extraction use to decide which field a number belongs to?**

- **Option A:** The file name of the scan
- **Option B:** The size of the scanned file
- **Option C:** Where the number stands on the page, and the label beside it
- **Option D:** The time when the note was scanned

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** A file name is chosen by whoever saved the scan. It says nothing about one number on the page.
- **Option B (Incorrect):** The file's size depends on the picture as a whole, so it can't tell one number from another.
- **Option C (Correct):** Field extraction looks at where a text stands and which label sits next to it. So a number beside the word order is read as the order number, wherever the note prints it.
- **Option D (Incorrect):** The scan time is the same for every number on the note, so it can't separate them.

---

## Question 22 (`D2.2.1`)

Larkspur Hotels' agent must find the language of each guest message and hide personal details, with the same structured result every time. The developer wants no Azure Language REST calls in the agent's code.

**What should the developer add to the agent?**

- **Option A:** The Azure Language MCP server, as a tool
- **Option B:** A higher temperature
- **Option C:** Code Interpreter
- **Option D:** A second chat model deployment

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** The MCP server plugs Azure Language into the agent as a tool. So the agent gets the same structured result every run, with no REST calls in its code.
- **Option B (Incorrect):** Temperature makes a chat model's wording more or less varied. A chat model still can't promise the same structured result every run.
- **Option C (Incorrect):** Code Interpreter writes and runs small programs, for example to add up numbers. It has no language detection or redaction of its own.
- **Option D (Incorrect):** A second chat model answers in wording that may differ each run, and the hotel asked for the same result every time.

---

## Question 23 (`D1.1.6`)

The Northgate Courier publishes AI-written news summaries. One summary gets a council vote wrong. Asked who will fix it, the editor says: the AI wrote it, so the mistake isn't ours.

**Which principle does the editor's answer ignore?**

- **Option A:** Transparency
- **Option B:** Reliability and safety
- **Option C:** Fairness
- **Option D:** Accountability

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Transparency means readers are told that AI wrote the summary. Telling them doesn't settle who fixes the mistake.
- **Option B (Incorrect):** Reliability and safety asks for testing, because AI can be wrong. The wrong summary shows that risk, yet the editor's answer is about who is responsible.
- **Option C (Incorrect):** Fairness is about a group being treated worse, and nobody here is treated worse than anyone else.
- **Option D (Correct):** Accountability means people answer for what the system does, never the AI. The paper published the summary, so the paper answers for it.

---

## Question 24 (`D2.4.2`)

Greenhollow sends photos of crate labels to a Content Understanding analyzer whose schema holds three fields: farm, crop and weight.

**What comes back for each field?**

- **Option A:** A new photo with a box drawn around the field
- **Option B:** Its value and a confidence score, in JSON
- **Option C:** A spoken summary of the label
- **Option D:** The label's raw text, with no field names

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Drawing boxes is object detection, and it returns no named values.
- **Option B (Correct):** Content Understanding returns the fields of the schema in JSON. Each one carries the value it found and a confidence score, so the app can check the unsure ones.
- **Option C (Incorrect):** A spoken summary would be speech synthesis. The service returns data that an app can store.
- **Option D (Incorrect):** Raw text without names is what plain optical character recognition gives. The schema is there to name each value.

---

## Question 25 (`D2.3.1`)

Larkspur's app sends a photo of a handwritten guest feedback card to a deployed vision-enabled model, together with the question: What did this guest complain about?

**What can the model do with this request?**

- **Option A:** Return only the photo's pixel values
- **Option B:** Draw a box around each word on the card
- **Option C:** Make a new picture of the card
- **Option D:** Read the writing in the photo and answer the question in plain words

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Pixel values are how the computer stores the photo. The model works from them, and it answers in words.
- **Option B (Incorrect):** Boxes around things are object detection. The guest's complaint is a meaning, and no box gives a meaning.
- **Option C (Incorrect):** Making new pictures is image generation, and nobody asked for a picture.
- **Option D (Correct):** A multimodal model takes in the picture and the question together. So it can read the text in the image and answer about it in plain words.

---

## Question 26 (`D1.3.3`)

Pellingham Playhouse uses speech synthesis for its foyer announcements. Every word is pronounced correctly, yet the voice sounds flat and robotic.

**Which part of speech synthesis should improve?**

- **Option A:** The prosody
- **Option B:** The acoustic model
- **Option C:** The phonemes
- **Option D:** Batch transcription

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** Prosody is the rhythm and melody of speech: pitch, pauses and stress. Flat prosody makes a voice sound robotic, even when every sound is right.
- **Option B (Incorrect):** The acoustic model matches slices of sound to phonemes during speech recognition. Here audio is made, so it plays no part.
- **Option C (Incorrect):** Phonemes are the small sounds that words are made of. They're already right, because every word is pronounced correctly.
- **Option D (Incorrect):** Batch transcription writes down many recorded files as one job. That's speech recognition, which runs the other way.

---

## Question 27 (`D2.1.5`)

An Ashcombe Bank developer writes a Python app for the branch help agent in the bank's Foundry project. The code connects to the project, then gets a client for one agent.

**Which value does the code pass to say which agent should answer?**

- **Option A:** The model's deployment name
- **Option B:** The agent's name
- **Option C:** The API key of the project
- **Option D:** The region of the Foundry resource

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** A deployment name picks a deployed model. The agent brings its own model, instructions and tools, so the code names the agent.
- **Option B (Correct):** Each agent in the project has a name. The code asks the project for a client bound to that agent, by its name.
- **Option C (Incorrect):** A key proves who is calling, yet it names no agent. An agent client also signs in with Entra ID, because a project can hold privileged resources.
- **Option D (Incorrect):** The region says where the computers stand. Every agent in the project shares it, so it can't pick one.

---

## Question 28 (`D1.3.2`)

The Northgate Courier tags its archive of council stories. Plain word counts put council at the top of every story, so every story gets the same tag.

**Which technique finds the words that set one story apart from the rest?**

- **Option A:** Removing stop words
- **Option B:** Sentiment analysis
- **Option C:** Counting how often each word appears in the story
- **Option D:** TF-IDF

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Stop words are very common little words, such as the word the. Council isn't one of them, so it stays on top.
- **Option B (Incorrect):** Sentiment analysis says whether a story sounds positive or negative. It picks out no words.
- **Option C (Incorrect):** That's the plain count that put council on top in the first place. A word can be frequent and still say nothing about this story.
- **Option D (Correct):** TF-IDF scores a word high when it's frequent in this story and rare in the others. Council is in every story, so its score drops.

---

## Question 29 (`D2.2.3`) *(Choose two)*

Silverbrook Water's app will read outage alerts aloud with the Azure Speech text-to-speech SDK.

**Which two things does the app need to give Azure Speech? Choose two.**

- **Option A:** The text to be spoken
- **Option B:** A microphone to record from
- **Option C:** A batch transcription job
- **Option D:** The voice to speak it in

**Correct answer:** Option A and Option D

**Why each option works or fails:**
- **Option A (Correct):** Speech synthesis turns written text into spoken audio, so the text is its input.
- **Option B (Incorrect):** A microphone records speech for speech recognition. Here audio comes out, through a speaker or into a file.
- **Option C (Incorrect):** Batch transcription writes down many recorded files later. That turns audio into text, the opposite of this job.
- **Option D (Correct):** The service offers many voices, so the app names the one that should speak, such as a neural voice.

---

## Question 30 (`D1.3.1`) *(Choose two)*

Pellingham Playhouse is reviewing four ideas for AI.

**Which two ideas are generative AI workloads? Choose two.**

- **Option A:** Count the empty seats in a photo of the hall
- **Option B:** Draft a short description of each new show for the website
- **Option C:** Create a poster picture from a description of the play
- **Option D:** Find the language of each email from abroad

**Correct answer:** Option B and Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Counting seats in a photo is computer vision: it says what is in a picture and makes nothing new.
- **Option B (Correct):** Drafting a description makes new text from a request, which is generative AI.
- **Option C (Correct):** A poster made from a description is new content too, so generative AI makes pictures as well as text.
- **Option D (Incorrect):** Finding a language is text analysis. It reads the email and creates nothing.

---

## Question 31 (`D2.1.1`) *(Choose two)*

A Larkspur Hotels developer sorts four lines for the guest assistant.

**Which two lines belong in the system prompt? Choose two.**

- **Option A:** Always answer in a friendly, brief tone
- **Option B:** What time is check-out on Sunday?
- **Option C:** Never share another guest's booking details
- **Option D:** Can I bring my dog to the room?

**Correct answer:** Option A and Option C

**Why each option works or fails:**
- **Option A (Correct):** A rule about tone holds for every chat, so the builder sets it once in the system prompt.
- **Option B (Incorrect):** Check-out time is what one guest asks this time. That's a user prompt.
- **Option C (Correct):** A privacy rule must hold whatever a guest types, so it belongs in the system prompt too.
- **Option D (Incorrect):** A question about a dog is one guest's own question, which makes it a user prompt as well.

---

## Question 32 (`D2.4.3`)

Pellingham Playhouse records every rehearsal on video. For each recording, the director wants a summary, who spoke, and a list of the changes asked for, as fields.

**Which approach fits best?**

- **Option A:** Azure Speech speech to text on the sound
- **Option B:** Image classification of every frame
- **Option C:** Azure Content Understanding with a video analyzer and a schema of those fields
- **Option D:** Sora 2

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Speech to text gives the words that were spoken. The summary and the list of changes would still have to be made by hand.
- **Option B (Incorrect):** Image classification gives each frame one label. It hears nothing, so it can't list what the director asked for.
- **Option C (Correct):** Content Understanding turns a recording into fields. So a video analyzer with this schema returns the summary, the speakers and the changes as named values.
- **Option D (Incorrect):** Sora 2 makes new videos from a description. Here a video is read, and nothing new is made.

---

## Question 33 (`D1.2.1`)

A Silverbrook Water engineer types the start of a notice into a chat model: Water will be off on Monday because. The model finishes the sentence.

**How does the model write the rest of the sentence?**

- **Option A:** It looks the sentence up in a store of past notices
- **Option B:** It copies the closest sentence it saw during training
- **Option C:** It predicts a likely next token, adds it, and repeats until the answer ends
- **Option D:** It asks a search engine for the reason

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Nothing is looked up. The model writes from patterns it learned, which is why the same prompt can get different words.
- **Option B (Incorrect):** The model learned which words are likely to follow each other. It builds a new sentence from those patterns, token by token.
- **Option C (Correct):** A language model writes one token at a time. Each new token joins the text, and the next one is picked from the likely ones, until the model decides the answer is done.
- **Option D (Incorrect):** A chat model on its own has no search tool. With no tool, it answers from what it learned.

---

## Question 34 (`D2.1.3`)

A Quayline developer is writing a Python chat app. The endpoint, the key and the deployment name are typed straight into the code, and the code is about to be shared with the team.

**Where should these values go instead?**

- **Option A:** Into environment variables that the app reads when it starts
- **Option B:** Into the system prompt
- **Option C:** Into the user prompt of each request
- **Option D:** Into a comment at the top of the code

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** An environment variable keeps a setting outside the code, and the program reads it when it starts. So the key stays off the shared code.
- **Option B (Incorrect):** The system prompt is text sent to the model. A key placed there travels with every question, and it still sits in the code.
- **Option C (Incorrect):** A user prompt is the question the model reads. Sending the key to the model exposes it, and it does nothing there.
- **Option D (Incorrect):** A comment is still part of the code, so the key would be shared along with it.

---

## Question 35 (`D1.1.3`)

Ashcombe Bank saves its chat assistant's conversations to improve the service. The conversations hold customers' names and account numbers.

**Which practice best supports privacy and security?**

- **Option A:** Tell customers at the start that they're chatting with AI
- **Option B:** Test the assistant with customers of every age
- **Option C:** Hide names and account numbers before saving, and let only the team that needs them read the conversations
- **Option D:** Name a manager who answers for the assistant

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Telling customers about AI is transparency. Their account numbers would still be stored.
- **Option B (Incorrect):** Testing with every age group checks for fairness and inclusiveness. The data would still be stored as it is.
- **Option C (Correct):** Privacy and security keeps personal data to what is needed, shown only to those who need it. So redaction hides the details before they're stored, and access stays with the team.
- **Option D (Incorrect):** A manager who answers for the assistant is accountability. The account numbers would still be exposed.

---

## Question 36 (`D2.3.3`) *(Choose two)*

Greenhollow's app sends leaf photos to a deployed vision-enabled model with the OpenAI Python library.

**Which two ways can the app prove that it's allowed to call the model? Choose two.**

- **Option A:** An API key of the Foundry resource
- **Option B:** A Microsoft Entra ID sign-in
- **Option C:** The model card
- **Option D:** The deployment type

**Correct answer:** Option A and Option B

**Why each option works or fails:**
- **Option A (Correct):** An API key is a long text that only you and the service know, so a request that carries it is accepted.
- **Option B (Correct):** Entra ID knows who you are and what you may do. A model deployment accepts that sign-in in place of a key.
- **Option C (Incorrect):** A model card describes what a model is good at. It's a page in the catalog, and it proves nothing about the caller.
- **Option D (Incorrect):** The deployment type decides how a deployment handles requests and how you pay. It grants no access.

---

## Question 37 (`D1.3.4`)

The Northgate Courier makes a cartoon of the town hall with an image generation model. A reader asks how the picture was made.

**How does a diffusion model make a new picture?**

- **Option A:** It finds the closest photo on the web and edits it
- **Option B:** It starts from random dots and cleans them up, step by step, until the picture fits the words
- **Option C:** It gives the prompt one label and returns a stock picture with that label
- **Option D:** It draws a box around each thing named in the prompt

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Nothing is fetched from the web. The picture is new, which is why it can show a scene that never happened.
- **Option B (Correct):** Diffusion starts from random dots and removes noise step by step. After each step it compares the picture with the prompt, until the two match.
- **Option C (Incorrect):** One label for a whole picture is image classification, which reads pictures and makes none.
- **Option D (Incorrect):** Boxes around things are object detection, which finds things in a picture that already exists.

---

## Question 38 (`D2.2.3`)

Ashcombe Bank's voice agent gives accurate answers about savings accounts. Each answer runs for a minute, and callers lose track.

**What should the bank change first?**

- **Option A:** Pick a different voice
- **Option B:** Increase the silence duration for turn detection
- **Option C:** Add instructions to answer in one or two short sentences, and to ask one question at a time
- **Option D:** Turn on interim responses

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** A voice changes how the answer sounds. A long answer stays just as long in any voice.
- **Option B (Incorrect):** Silence duration decides when the caller has finished speaking. It changes when the agent starts, and the answer is still a minute long.
- **Option C (Correct):** Length and style are set by the agent's instructions. So asking for short replies and one question at a time makes an answer easy to follow by ear.
- **Option D (Incorrect):** An interim response covers a wait while the agent works. These answers arrive on time and then run long, so a filler only adds words.

---

## Question 39 (`D2.3.2`)

Pellingham Playhouse made a short trailer with Sora 2. The director likes all of it, apart from the colour of the sky, and wants only that changed.

**Which approach fits best?**

- **Option A:** Remix the existing video with Sora 2
- **Option B:** Generate a new video from a fresh text prompt
- **Option C:** Send each frame to an image generation model
- **Option D:** Run the trailer through Content Understanding

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** Sora 2 can remix a video, which makes a targeted edit to the clip. So the rest of the trailer stays as the director liked it.
- **Option B (Incorrect):** A new video from text starts again from nothing, so the parts the director liked could come out different.
- **Option C (Incorrect):** An image generation model makes still pictures from words. It doesn't edit a video clip.
- **Option D (Incorrect):** Content Understanding reads a video and returns fields. It changes nothing in the picture.

---

## Question 40 (`D1.2.3`) *(Choose two)*

At peak times, Silverbrook Water's chat app gets rate limit errors from its deployment. The deployment's tokens per minute limit can't be raised this month.

**Which two changes in the app reduce these errors? Choose two.**

- **Option A:** Raise the temperature
- **Option B:** Lower the max output tokens
- **Option C:** Add a longer system prompt
- **Option D:** Send fewer requests at the same time

**Correct answer:** Option B and Option D

**Why each option works or fails:**
- **Option A (Incorrect):** Temperature changes how varied the answers are. Each request uses as many tokens as before.
- **Option B (Correct):** A higher max output tokens setting uses up more of the tokens per minute. So a lower cap means each reply takes less, and the limit is reached later.
- **Option C (Incorrect):** A longer system prompt is sent with every request, so each one uses more tokens. That makes the errors worse.
- **Option D (Correct):** Fewer requests at the same time spread the tokens over the minute, so fewer of them pass the limit and get refused.

---

## Question 41 (`D2.4.1`)

Ashcombe Bank reads supplier invoices with a Content Understanding schema that has an invoice number field. Some suppliers print Invoice No., some print Reference, and one prints the number with no label at all.

**What will the analyzer do with the invoice number field?**

- **Option A:** Fill it only where the label says invoice number exactly
- **Option B:** Map each of these numbers to it, because the schema is applied by meaning
- **Option C:** Ask for a separate analyzer for each supplier
- **Option D:** Return the text of each invoice with no fields

**Correct answer:** Option B

**Why each option works or fails:**
- **Option A (Incorrect):** Exact label matching is how a fixed template works. Content Understanding looks for what a value means.
- **Option B (Correct):** A schema is applied by meaning, so a field is found even when its label differs or is missing. Each supplier's number lands in the same field.
- **Option C (Incorrect):** One analyzer applies the same schema to every invoice, which is the point of having a schema.
- **Option D (Incorrect):** Text with no fields is what plain optical character recognition gives. The schema asks for the field.

---

## Question 42 (`D2.1.4`)

A Hartwell developer has a deployed model in the playground, with instructions and a web search tool that work well. Several apps should use this setup without each one sending its own system prompt.

**What should the developer do in the playground?**

- **Option A:** Start a new chat
- **Option B:** Lower the temperature
- **Option C:** Raise the tokens per minute limit
- **Option D:** Save the setup as an agent

**Correct answer:** Option D

**Why each option works or fails:**
- **Option A (Incorrect):** A new chat only clears the conversation history. The setup still lives in the playground alone.
- **Option B (Incorrect):** Temperature sets how varied the answers are. It packages nothing for other apps.
- **Option C (Incorrect):** Tokens per minute is how much work the deployment may handle. It changes capacity, and each app would still need the instructions.
- **Option D (Correct):** Saving as an agent keeps the model, its instructions and its tools together under one name. Apps then call the agent, so none of them sends its own system prompt.

---

## Question 43 (`D2.2.1`) *(Choose two)*

A Silverbrook Water developer uses the Azure Language SDK to detect the language of customer emails, with key authentication.

**Which two values does the app need to create the client? Choose two.**

- **Option A:** The endpoint of the Foundry resource
- **Option B:** The model's deployment name
- **Option C:** A key of the resource
- **Option D:** The name of an agent

**Correct answer:** Option A and Option C

**Why each option works or fails:**
- **Option A (Correct):** The endpoint is the web address where Azure Language waits for requests, so the client needs it first.
- **Option B (Incorrect):** Azure Language is a ready-made service, and the app deploys no model for it. A deployment name has nothing to point at here.
- **Option C (Correct):** With key authentication, the key proves that the request is the app's. So the client is made from the endpoint and the key.
- **Option D (Incorrect):** An agent's name picks an agent in a project. The SDK talks to the language service directly.

---

## Question 44 (`D2.3.3`)

A Quayline developer has tested photo questions with a vision-enabled model in the playground, and now wants Python code that does the same.

**Where is the quickest place to start?**

- **Option A:** The model's code tab in the playground, set to Python
- **Option B:** The resource group in the Azure portal
- **Option C:** The model card's benchmark scores
- **Option D:** The Azure Speech playground

**Correct answer:** Option A

**Why each option works or fails:**
- **Option A (Correct):** The playground offers sample code for the deployed model, in the language you pick. The developer then adds the image to the input, next to the text.
- **Option B (Incorrect):** A resource group holds the Azure resources that belong together. It lists them, and it offers no code.
- **Option C (Incorrect):** Benchmark scores compare models on standard tests. They help to pick a model, and they write no code.
- **Option D (Incorrect):** The Azure Speech playground is for speech. A photo question goes to the vision-enabled model.

---

## Question 45 (`D2.4.4`)

Hartwell University's app sends scanned school certificates to a Content Understanding analyzer. The app prints the text part of the result and sees every line, but the applicant's name isn't there as a named value.

**Which part of the result should the app read instead?**

- **Option A:** The text part again, line by line
- **Option B:** The analyzer ID
- **Option C:** The fields
- **Option D:** The endpoint

**Correct answer:** Option C

**Why each option works or fails:**
- **Option A (Incorrect):** Reading the text again only gives the same lines. Which line holds the name is exactly what the fields answer.
- **Option B (Incorrect):** The analyzer ID only says which analyzer ran.
- **Option C (Correct):** Each content item in the result holds its text and its fields. The fields hold the named values of the schema, each with a confidence score.
- **Option D (Incorrect):** The endpoint is the web address that the request went to. It holds no results.

---

All organizations and scenarios in this practice exam (Ashcombe Bank, Greenhollow Farm Co-operative, Hartwell University, Larkspur Hotels, the Northgate Courier, Pellingham Playhouse, Quayline Logistics, and Silverbrook Water) are fictional examples created for this course.
