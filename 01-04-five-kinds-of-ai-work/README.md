# 01-04 Five kinds of AI work: which one does this task need?

Sam's bag photo, his receipt, his voicemail, Dale's angry message and a question about the baggage policy all land on the desk. Each one needs a different kind of AI work. Ask for the wrong kind, and Tom in the warehouse gets numbers he can't match, or Rosa's team gets a paragraph when all it needs is a total. In this lesson you sort the desk's work into five kinds, and you see that one task can need two of them in a row.

## What to remember
- **AI workload:** a kind of job AI does, named by what goes in and what must come out.
- **Look at what you need back, not at the file.** Sam's bag photo and his receipt are both photos and went into the same `desk-chat`. The bag gave back a description Tom can match (computer vision). The receipt gave back the shop, the date and the total, 64.20 (information extraction).
- **The five kinds**, one row each on the desk map (`workload-map.md`):
  - **Generative AI and agents.** Generative AI makes new content, such as a text or a picture, in answer to what you ask. An **agent** also looks things up and carries out steps to finish a task, on top of answering. The exam lists the two together as *generative and agentic AI*.
  - **Text analysis:** facts pulled out of written text, such as who is named in it and how the writer feels.
  - **Speech:** spoken words in and text out, or text in and a voice out.
  - **Computer vision:** AI that says what is in a picture or a video.
  - **Information extraction:** named values out of a document, a picture or a recording, such as the total on a receipt.
- **Some jobs need two kinds in a row.** Sam's voicemail goes through speech (his words as text), then text analysis (his tag number and his mood). The desk's night line runs through speech at both ends, with an agent in the middle.

## For the exam
The exam describes a job and asks which AI workload it is. Find what goes in and what must come back, then pick the row. Microsoft's own wording settles the borderline cases:
- Hiding personal details, such as a passport number, before a text is stored is **text analysis**.
- Reading fields from forms, receipts and scans is **information extraction**.
- Describing, captioning or tagging a photo is **computer vision**.
- Translating written text is listed under **generative AI**; translating spoken words is listed under **speech**.

## Your turn: Sam's bag tag
1. Open `tag-clear.jpg` and decide which kind of work the warehouse needs from it. (Hint: Tom needs the tag number and the flight, not a description of the tag.)
2. In Foundry, open `desk-chat`'s playground in your project `juniper-desk` and start a new chat. Check that no tool is attached.
3. Click the paperclip, pick `tag-clear.jpg` and click **Open**.
4. Ask for the values you need, for example: `Read the tag number, the flight and the destination.` Send it.

End on the chat that shows the tag number right under your request. The tag reads JA 4829, flight JA 417, to Harbor City. That is information extraction: a picture went in, and named values came out.

Then sort the six desk tasks in `desk-tasks-to-sort.md`.

## What it costs
Each request in the playground costs a fraction of a cent. Nothing new is created in this lesson.

## Files
- `workload-map.md`: the desk map, with the five kinds of work, what goes in and what comes out.
- `desk-tasks-to-sort.md`: six desk tasks to sort into the five kinds, with the answers on the last page.
- `practice-question.md`: the lesson's exam-style question.
- `bag-sam.jpg`, `receipt-sam.jpg`: the two photos from the lesson, if you want to repeat it.
- `tag-clear.jpg`: Sam's bag tag, for your turn.

Juniper Air, its travelers and every message, photo and receipt in the course are made up for the course.
