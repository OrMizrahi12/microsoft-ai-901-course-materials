# 08-01 What a model can tell you about a picture

Four travelers sent photos of their missing bags this morning, starting with Sam's navy hard-shell suitcase. What can a computer vision model tell the baggage desk about a photo, and which kind of answer does each job at the desk need?

## What to remember

- **Image classification:** gives a whole picture one label (for example, `suitcase`, `backpack`, or `golf bag`). Useful when you only need to sort incoming reports into categories, with no information about where the item sits or what else is in the frame.
- **Object detection:** finds each item in a picture, gives it a label, and marks where it sits with a **bounding box**. Useful when you need to count items and locate each one.
- **Bounding box:** the straight rectangle drawn around a found item. Because an angled or rounded item does not fill a rectangle, a bounding box also scoops up background (in Sam's bag photo, more than a quarter of the suitcase's bounding box is wooden floor, beige wall, and the edge of a shoe rack, which pulls an average colour read toward warm grey-brown).
- **Semantic segmentation:** marks, dot by dot, which part of a picture belongs to which category. Excluding the floor, wall, and rack leaves only the suitcase's own dots, returning the bag's own navy blue and exact outline.
- **Multimodal model:** takes in pictures as well as text and answers in plain words (such as a description or an answer to a question). Useful when you need fine matching details—like a yellow ribbon on the handle, a green tree sticker on the corner, or scuff marks—even though it does not return a bounding box or exact outline.

## Vision task card

| Task | What comes back | At the desk |
|---|---|---|
| **Image classification** | One label for the whole photo | Sort reports by type of bag |
| **Object detection** | Each thing, its name, and its bounding box | Count bags and point to where each one sits |
| **Semantic segmentation** | The exact dots of each thing | Read the bag's own colour and exact outline |
| **Multimodal model** | Words: a description or answer to a question | Match fine shelf details (ribbon, sticker, scuff marks) |

**Rule:** pick by what the desk needs back—a type, a place, an exact shape, or words.

## For the exam

Look straight at what the scenario asks the model to return:
- **One label for the whole photo** -> image classification.
- **Count items and find where each one sits** -> object detection (bounding boxes). Remember that semantic segmentation marks every dot of a category, which asks for more than counting needs and merges two touching bags into one joined patch of bag dots.
- **Exact outline or separating foreground dots from background** -> semantic segmentation.
- **Describe details or answer an open question about an image in words** -> multimodal model.

The labels, bounding boxes, and segmented outline shown on the travelers' bag photos were drawn for this lesson to illustrate what each kind of vision task returns; the average colours inside the box and inside the shape were computed directly from Sam's bag photo and brightened by the same factor so both swatches are easy to compare on a dark screen.

## Files

This lesson has nothing to install or run. Try the practice question in `practice-question.md`.
