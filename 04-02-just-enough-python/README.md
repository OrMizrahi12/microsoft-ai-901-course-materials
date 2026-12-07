# 04-02 Just enough Python to read an AI app

Every tool Alex builds for Rosa's desk from here on is a short Python file. In this lesson you read four small programs line by line, predict what each one will print, and then run it to check.

## Five tiny programs in this folder
- `sam_report.py` — Variables (text in quotes and numbers without quotes) and how `print("traveler")` differs from `print(traveler)`.
- `hello_desk.py` — Writing a function (`def reports_per_person(...)`) and calling it with two inputs to get `156`.
- `reply_form.py` — Importing `Template` from Python's `string` library, making a `form` object, calling its `.substitute(...)` method, and reading its `.template` value with no brackets.
- `desk_reply.py` — All five shapes together in one 14-line program that writes Sam Whitaker's first reply and calculates the days left.
- `ines_reply.py` — A fifth program written for Inés Castillo to read and predict on your own before running (answers in `ines-reply-answers.md`).

## What to remember
- **Variable:** A name that holds a value so later lines can use it.
- **Function:** A named piece of code that does one job when you call it and can hand back a result.
- **Library:** Code that others wrote, added to your project so you do not have to write it yourself.
- **Object:** A thing in code that holds values and can do jobs for you.
- **Method:** A job an object can do, called with the object's name, a dot, and brackets.

## Before step 1
Make sure `(.venv)` appears at the start of your terminal prompt in `juniper-desk`. If it does not:

- **macOS / Linux:** `cd juniper-desk` then `source .venv/bin/activate`
- **Windows (PowerShell):** `cd juniper-desk` then `.venv\Scripts\activate`

Once `(.venv)` is active, every command below is the same on macOS, Linux, and Windows.

## The steps
The numbers match the plates in the video. When a numbered plate appears, pause and do that step.

1. Run `code sam_report.py`, paste the first five lines of `sam_report.py` (everything except the last `print("traveler")` line), and press `Ctrl+S` to save.
2. Run `python sam_report.py`.
   Expected output:
   ```text
   Traveler: Sam Whitaker
   Open reports: 312
   ```
3. Add `print("traveler")` as line 6, save, decide what the third line will say, and run `python sam_report.py` again.
   Expected output:
   ```text
   Traveler: Sam Whitaker
   Open reports: 312
   traveler
   ```
4. Run `code hello_desk.py`, paste lines 1–5 of `hello_desk.py` (up to `return reports // people`), and save.
5. Decide whether it will print a number or nothing, then run `python hello_desk.py`.
   Expected output: *(nothing printed — the prompt returns right away)*
6. Add lines 7 and 8 (`share = reports_per_person(open_reports, people_on_desk)` and `print("Reports for each person:", share)`), save, and run `python hello_desk.py` again.
   Expected output:
   ```text
   Reports for each person: 156
   ```
7. Run `code reply_form.py`, paste lines 1–5 of `reply_form.py` (everything except `print(form.template)`), and save.
8. Run `python reply_form.py`.
   Expected output:
   ```text
   Dear Sam Whitaker, we are tracing your bag from flight JA 417.
   ```
9. Add `print(form.template)` as line 6, save, and run `python reply_form.py` again.
   Expected output:
   ```text
   Dear Sam Whitaker, we are tracing your bag from flight JA 417.
   Dear $name, we are tracing your bag from flight $flight.
   ```
10. Run `code desk_reply.py`, paste all 14 lines of `desk_reply.py`, and save. Read every line and predict the first two words of the letter before running it.
11. Run `python desk_reply.py`.
    Expected output:
    ```text
    Dear Sam Whitaker, we are tracing your bag from flight JA 417.
    Days before it counts as lost: 2
    ```
12. Open `ines_reply.py`. Read every line, say out loud what each of the four `print` lines will output (watch the quotes and the brackets), then run `python ines_reply.py` and check `ines-reply-answers.md`.
