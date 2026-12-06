# 08-02 How a machine sees: pixels, filters and patches

Sam sent a photo of his missing bag: navy, hard shell, a yellow ribbon on the handle. You take that in at a glance. This lesson follows the same photo through a model, down to its numbers, and then turns the light down to ask what still holds.

## What to remember
- **Pixel:** one dot of a picture. Each pixel is stored as three numbers, how much red, green and blue, each from 0 to 255. Sam's photo has over 1.5 million of them. On the ribbon a pixel reads about 253 · 227 · 100 (a lot of red and green, little blue: yellow on a screen).
- **Image filter:** a small grid of numbers slid over the picture's numbers. At every position you multiply each pair and add them up. The filter in the lesson has an 8 in the middle and -1 all around: where neighbours match, the sum is 0; where they differ, the sum jumps. That is how edges appear, without anything knowing what a suitcase is.
- **Convolutional neural network (CNN):** a model that learns its own filters from photos that carry a label, and stacks them layer on layer: edges, then corners and curves, then parts, then the whole thing. It ends in image classification: one label for the whole photo.
- **Vision transformer (ViT):** a model that cuts the photo into small squares called patches, turns each patch into an embedding, and relates every patch to every other with attention, the same idea you met with text.
- **Multimodal model:** trained on photos together with the sentences that describe them, so it can answer a question about a picture in words.

## What the light does
With the light turned down to about a third, the filter still finds the outline in the same places, only fainter, because every number drops together. The colour numbers move: the navy of the case goes from about 32 · 32 · 51 to about 11 · 11 · 18, close to black. So trust the shape of a photo taken under a weak lamp, and check its colour against the traveler's report.

## For the exam
In a CNN, the filters pull out numbers that describe what is in the picture. A question that needs one label points to image classification; a question that needs an answer in words about a picture points to a multimodal model (patches, attention, and words learned together with pictures).

The arcs and number strips of the patch diagram are a picture of the idea; a real model works out its own weights and embeddings.

## Files
This lesson has nothing to install or run. The practice question is in `practice-question.md`.
