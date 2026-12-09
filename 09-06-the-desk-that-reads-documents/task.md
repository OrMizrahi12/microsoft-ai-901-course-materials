# Your turn: make the extraction app check the policy's limit

Change the extraction app alone: in your `juniper-desk` folder, copy `read_values.py` to `read_try.py` and open the copy. Under line 32, the line that marks a score under the desk's 0.80 line, add two lines: when the field is the total and the total is over 60, the check says `"  <- over 60 a day: a person checks"`. Save, and run the copy on Sam's receipt with the desk's receipt reader: `python read_try.py media/receipt-sam.jpg juniper_receipt`. The screen to end on: the terminal with the receipt's four rows, the total row marked `over 60 a day: a person checks`, and any value scored under 0.80 still marked `a person checks`. Hint: lines 33 and 34 already send one field to a person by its name; the policy pays up to 60 dollars a day.

## Steps

1. In your `juniper-desk` folder, with the virtual environment on: `cp read_values.py read_try.py` (Windows Command Prompt: `copy read_values.py read_try.py`).
2. Open `read_try.py` and go to line 32 (`Ctrl+G`, then `32`; the same keys on a Mac), then to the end of that line (`End`; on a Mac, `Cmd+Right`). Line 32 is `check = "" if score >= THRESHOLD else "  <- a person checks"`.
3. Press Enter and type the first line below; press Enter again and type the second. The editor indents them for you: the first four spaces in, the second eight. Save.
4. Run `python read_try.py media/receipt-sam.jpg juniper_receipt`.
5. Read the four rows: the total is marked for the policy; a value under the line keeps its own mark.

`read_values.py` stays as it was. Keep `read_try.py`, or delete it: you will not need it again later in the course.

## Solution

Lines 32 to 37 of `read_try.py`:

```python
    check = "" if score >= THRESHOLD else "  <- a person checks"
    if name == "total" and (field.value or 0) > 60:
        check = "  <- over 60 a day: a person checks"
    if name == "tagNumber" and field.value not in known_tags:
        check = "  <- no such tag: a person checks"  # sure is not the same as right
    print(f"{name:<15}{str(field.value)[:19]:<20}{score:.2f}{check}")
```

Line 33 asks two things of each field: is its name `total`, and is its value over 60? `(field.value or 0)` counts a missing total as 0, the same way line 31 counts a missing score. Line 34 then gives that row its own mark. The total on Sam's receipt is read right, and the reader is sure of it; the policy still pays him 60 of it, and a person on the desk signs that payment. Run the copy on the worn tag and nothing changes: its fields have other names.

The receipt's scores can differ a little from one run to the next: what matters is the mark on the total row.

If the run stops, read the last line of the error: `IndentationError` means a line is not lined up under the one above it (four spaces for `if`, eight for `check`); `SyntaxError` is a typing slip, with its line number; `"not found"` means check the analyzer name after the file, `juniper_receipt`.

## Extra

The policy pays up to 60 dollars a day for up to five days. Change `60` to a named constant at the top of the copy, beside `THRESHOLD`, such as `DAILY_LIMIT = 60` on a new line 27, and use that name in place of `60` where the total is compared (now line 34). The app prints the same, and the day the policy changes, one line changes with it.
