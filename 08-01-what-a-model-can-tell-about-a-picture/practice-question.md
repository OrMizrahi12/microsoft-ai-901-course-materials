# Practice question: 08-01

A baggage-handling tool inspects photos of suitcases on a conveyor belt and needs to measure the exact area of damaged fabric on each bag while ignoring the belt underneath. Which computer vision task fits this job best?

A. Image classification
B. Object detection
C. Semantic segmentation
D. A multimodal model's text description

<details>
<summary>Answer</summary>

**C. Semantic segmentation.** Measuring the exact area of damage while excluding the conveyor belt requires knowing, dot by dot, which part of the picture belongs to the damaged region and which part belongs to the background.

- A. Image classification gives the entire photo one label (such as `damaged` or `intact`), with no shape or area.
- B. Object detection draws a straight bounding box around the damaged area, which also scoops up undamaged fabric or belt around irregular edges.
- D. A multimodal model describes the damage in words, which helps a person read what happened but does not return an exact dot-by-dot region to measure.

</details>
