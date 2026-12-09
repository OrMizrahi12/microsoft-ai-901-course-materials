# The desk that reads documents, and exam practice for module 9

Learner materials for the Module 9 review of Microsoft Azure AI Fundamentals (AI-901).

## Files in this folder

- `practice-questions.md` — Five exam-style information extraction questions covering OCR vs. field extraction, prebuilt vs. custom analyzers, extraction vs. classification methods, audio/video fields without confidence scores, and confidence thresholds paired with business-rule checks, with explanations for every option.
- `task.md` — Your solo coding task: copy `read_values.py` to `read_try.py`, add two lines under the confidence threshold check to flag any total over 60 dollars a day, run the copy on Sam's receipt (`media/receipt-sam.jpg`) with `juniper_receipt`, and verify the marked output row, including the five numbered steps, the screen to end on, the solution lines, and an Extra challenge.

## Prerequisites

Run the solo task inside your existing `juniper-desk` folder with the virtual environment active, `read_values.py`, `schemas/`, `media/receipt-sam.jpg`, `media/tag-worn.jpg`, and `media/open-reports.csv` in place, signed in with `az login`, and your `juniper_receipt` and `juniper_tag` analyzers deployed on your Microsoft Foundry resource.
