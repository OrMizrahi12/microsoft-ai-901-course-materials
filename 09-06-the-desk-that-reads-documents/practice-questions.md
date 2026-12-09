# Module 9 practice: information extraction

Five exam-style items on information extraction. Answer each before you read the explanations.

## 1 · Identify techniques to extract information from text, images, audio, and videos

Pemberton Cafés' expense app runs optical character recognition on photos of receipts. A rule in the app takes the first number after the word TOTAL as the amount spent. On some receipts it records the cash the customer handed over instead.

**Why does a rule on the text alone pick the wrong number?**

- A. The text comes back in the order its lines were found, and nothing in it says which number is the total
- B. The confidence of those receipts' text was too low
- C. The receipts must first be sorted by image classification
- D. Optical character recognition skipped the word TOTAL on those receipts

**Answer: A.** The words that decide: "takes the first number after the word TOTAL", "on the text alone".

- **A is right:** Reading the text of a picture gives every word and number and where each line stands, in the order the lines were found. On Sam's receipt the text listed 64.20 before the word TOTAL and 70.00, the cash, right after it. Which number is the total is a second step, field extraction: you list the values you want, and the reader matches each one by the label beside it (a key-value pair), where it stands, and what it looks like.
- **B is wrong:** A confidence score says how sure the reader is, never which number is which. Here every number was read right, and the rule still picked the wrong one.
- **C is wrong:** Image classification gives the whole picture one label, such as "receipt". It finds no amount.
- **D is wrong:** The rule found the word TOTAL, or it would have picked nothing. It took the number that came after that word in the text.

## 2 · Extract information from documents and forms by using Azure Content Understanding in Foundry Tools

Calloway Hotels reads restaurant receipts with the prebuilt receipt analyzer in Azure Content Understanding: the merchant, the date, and the total come back as fields. Finance now also wants to know whether any item on each receipt is alcohol. The prebuilt analyzer has no field for that.

**What should Calloway set up?**

- A. A custom analyzer whose schema keeps the three fields and adds one that a model works out from the items
- B. A lower confidence threshold for the prebuilt analyzer
- C. The Read analyzer, with a person searching each receipt's text for drinks
- D. The same prebuilt analyzer, run twice on each receipt

**Answer: A.** The words that decide: "has no field for that".

- **A is right:** A custom analyzer returns exactly the fields its schema lists, each with a name, a kind, a description, and how it is found. A value that is not printed in one place on the receipt is worked out by a model from what it sees, just as the baggage desk's own receipt analyzer added `essentialsOnly`.
- **B is wrong:** A threshold sorts the values that came back. It never adds a field that is not in the list.
- **C is wrong:** Read gives only raw text, and a person reading every receipt by hand is the work the analyzer was meant to take off the team.
- **D is wrong:** A prebuilt analyzer returns Microsoft's fixed list of fields on every run. Running it again adds nothing.

## 3 · Extract information from images by using Content Understanding

Merrow Parking photographs the permit on each car's windshield and sends the photo to its own analyzer. The schema has two fields: `permitNumber`, printed on the permit, and `permitCondition`: clean, faded, or torn.

**How should each field be found?**

- A. `permitNumber` read off the photo; `permitCondition` picked by a model from the three words
- B. Both read off the photo
- C. Both picked by a model from a list of words
- D. `permitNumber` picked from a list; `permitCondition` read off the photo

**Answer: A.**

- **A is right:** A value printed on the permit has a place on the photo, so it is read off it (`extract`). Whether a permit is torn is not printed anywhere, so a model looks at the whole picture and picks one of the words you list (`classify`), just as the baggage desk's `tagCondition` picks `clear` or `damaged`.
- **B is wrong:** No permit prints the word "torn" on itself, so there is nothing to read.
- **C is wrong:** A permit number is not one of a few words you could list ahead of time. It is printed, so it is read.
- **D is wrong:** It swaps the two methods. The printed number would be picked from a list, and the condition read from print that is not there.

## 4 · Extract information from audio and video by using Content Understanding

Coldwater Couriers sends each driver's voice note to its own audio analyzer in Content Understanding, with fields for the parcel number and the delivery address. The team planned to send every value scored under 0.80 to a person, but the values come back with no confidence score.

**How can the app still catch a misheard parcel number before anyone acts on it?**

- A. Check each parcel number against the list of parcels out for delivery
- B. Treat a value with no score as sure, and pass it on
- C. Send the voice notes to the prebuilt invoice analyzer instead
- D. Lower the threshold to 0.50

**Answer: A.**

- **A is right:** Values worked out from a recording come back with no confidence score, because nothing was read off a printed page to measure the reading against. So the values the app acts on are checked against records the company already holds, just as Tom's torn tag was checked against the open reports.
- **B is wrong:** No score is not a high score. The baggage desk's own app counts a missing score as 0 so such a value goes to a person: the safe direction.
- **C is wrong:** An invoice analyzer handles invoices. A voice note needs an audio analyzer.
- **D is wrong:** With no score there is nothing to compare against any line, and a lower line only lets more misreadings through.

## 5 · Build a lightweight application with information extraction capabilities by using Content Understanding

Halden Library's app reads returned-book slips with Content Understanding. It sends a value to a person when its score is under 0.80, and a book number when it isn't in the catalog. One slip comes back: `bookNumber` `BK-20417` at `0.94`, `borrower` `M. Osei` at `0.77`, `returnDate` `2026-12-02` at `0.88`. `BK-20417` isn't in the catalog.

**Which values does the app send to a person?**

- A. `bookNumber` and `borrower`
- B. `borrower` only
- C. `bookNumber` only
- D. None: the three scores average over 0.80

**Answer: A.**

- **A is right:** The borrower scores 0.77, which falls under the 0.80 line, and the book number scores 0.94 yet fails the catalog check, just as the worn tag's `JA 4329` scored 0.90 and was still caught by the open-reports check.
- **B is wrong:** It forgets the catalog check. A confidence score says how sure the reader is, not whether the value is right.
- **C is wrong:** It forgets the confidence threshold. 0.77 is under 0.80.
- **D is wrong:** The threshold applies to each field on its own. Averaging three scores would hide the one uncertain value.
