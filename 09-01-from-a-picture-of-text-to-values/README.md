# Lesson 09-01: From a picture of text to values you can use

This kit gives you Sam's receipt photo and a quick reference comparing plain text from **Read** against named fields from the **Receipt** reader.

## What is in this folder

- `receipt-sam.jpg` — Sam's receipt photo from Harbor Outfitters (`1220 x 1708`).
- `text-vs-fields.md` — Side-by-side comparison of Read's plain text against the Receipt reader's named fields.
- `text-vs-fields.png` — Visual reference card matching the lesson's side-by-side comparison.

## Try it yourself: Read on Sam's receipt

Follow steps 1 to 3 in your `juniper-desk` project in Microsoft Foundry (`ai.azure.com`).

1. **Build › Services › Document Intelligence**
   - Open your `juniper-desk` project, select **Services** in the left side bar, and open **Document Intelligence**.
   - Find the **Content extraction** group and open **Read**.
2. **Read › upload Sam's receipt**
   - If Foundry asks you to set up models first, choose **Cancel** — **Read** needs no model setup.
   - Select **Browse for files** and upload `receipt-sam.jpg` from this folder.
3. **Run**
   - Select **Run** and wait about six seconds for the result.
   - On the **Paragraphs** tab, click **HARBOR OUTFITTERS**, **Date: 11/21/2026**, and **Time: 10:42** to see each line's bounding box light up on Sam's receipt photo.
   - Switch to the **Markdown** tab and scroll to the totals:
     - `58.50` · `Subtotal` · `5.70` · `Sales tax 9.75%` · `64.20` · `TOTAL` · `70.00` · `Cash` · `5.80` · `Change`
   - Notice why `64.20` appears *before* `TOTAL` and `70.00` (cash) appears right *after* `TOTAL`: Sam photographed the receipt at a slight tilt, so the right side sits slightly higher than the left.

## Key terms

- **Optical character recognition (OCR):** Turns printed or written letters in a picture into searchable text, along with where each line stands.
- **Field:** One named value you ask a reader to pull out of a document (such as `TotalAmount` or `TransactionDate`).
- **Schema:** A list of the fields you want from a document, with a name and a kind for each one.
- **Key-value pair:** A printed label sitting beside its matching value (such as `TOTAL` and `64.20`, or `Date:` and `11/21/2026`).
