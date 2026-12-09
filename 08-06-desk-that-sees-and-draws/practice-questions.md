# Module 8 practice: computer vision and image generation

Four exam-style items on computer vision and image generation. Answer each before you read the explanations.

## 1 · Identify features and capabilities of computer vision and image-generation models
Fernbrook Wildlife Park's trail cameras take thousands of photos each night. Rangers want every photo sorted into
one folder: deer, fox, badger or empty. They don't need to know where the animal is in the picture.

**Which computer vision technique fits one folder per photo, when where doesn't matter?**

- A. Image classification
- B. Object detection
- C. Semantic segmentation
- D. Image generation

**Answer: A.**
- A is right: image classification gives a whole picture one label, and one label is one folder. On the photo Sam
  sent, one label would say "suitcase", and nothing more.
- B is wrong: object detection finds each thing in the picture and puts a box around it, with where it is. That's
  more than a folder needs, and the rangers said where doesn't matter.
- C is wrong: semantic segmentation marks, dot by dot, which part of the picture belongs to which thing: an exact
  shape that nobody here asked for.
- D is wrong: image generation makes a new picture from words. It sorts nothing.

## 2 · Interpret visual input in prompts by using a deployed multimodal model
Holloway Pet Clinic's app sends a deployed multimodal model the question "What breed is the dog in this photo?"
The model answers that it can't see any photo.

**What is the most likely cause?**

- A. The request held only the question, with no picture part
- B. The photo is too big for the deployment's token limit
- C. The temperature is too low for pictures
- D. The photo must first go to an image generation model

**Answer: A.** The words that decide: "answers that it can't see any photo". The request got through and was
answered, so the model read everything it was sent.
- A is right: a model gets only what the request carries. To ask about a picture, the user's message holds two
  parts, the question and the picture; with the text part alone, the model has no photo to look at, as desk-chat
  said when it got the question with no photo.
- B is wrong: a request over the limit is turned away with an error, not answered. And a photo is counted as small
  squares, a couple of thousand tokens, not by its length as text.
- C is wrong: temperature changes how much the wording varies from one answer to the next, not what the model
  receives.
- D is wrong: an image generation model goes the other way, from words to a new picture. A multimodal model takes
  the picture itself.

## 3 · Create new visual outputs by using generative models
Marlow Estates asks a deployed image generation model for "a sunny two-bedroom apartment with a balcony at
12 Elm Road", to show on that apartment's listing.

**What does the picture that comes back show?**

- A. An apartment that fits the words, not the one at 12 Elm Road
- B. The apartment at 12 Elm Road, because its address is in the description
- C. A photo of the apartment found on the web, then edited
- D. The same picture each time the description is sent

**Answer: A.**
- A is right: an image model starts from random dots and cleans them up, step by step, until the picture fits the
  words. It has never seen that apartment, so it shows one that fits the description. On a listing, people must
  be told the picture was made by AI, and what it is not.
- B is wrong: the address is only more words for the picture to fit. The model looks nothing up.
- C is wrong: the model doesn't start from a photo at all. It starts from random dots.
- D is wrong: every request starts from new random dots, so the same words give another apartment, the way the
  same eight lines about Sam's bag gave another bag every time.

## 4 · Build a lightweight application that includes vision capabilities
Kettle Lane Hardware's app sends each product photo to a deployed multimodal model with "Describe this item." The
answers come back as long paragraphs. The shop wants four short lines for every photo: type, material, colour and
size.

**What should the developer add to the app?**

- A. Instructions with the four lines, sent with every request
- B. A higher limit on the answer's tokens
- C. An object detection model before the request
- D. A second deployment of the same model

**Answer: A.**
- A is right: instructions go with every request and shape every answer. The desk's vision app reads Tom's five
  lines from shelf-prompt.txt into every request it sends.
- B is wrong: a limit on the answer's tokens only cuts an answer off; it never puts it in order, and a higher one
  leaves room for longer paragraphs.
- C is wrong: object detection gives boxes and where things are, not lines to read.
- D is wrong: a second deployment is another running copy of the same model. Sent the same request, it writes the
  same kind of answer.
