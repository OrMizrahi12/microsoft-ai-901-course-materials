# Your turn: make the vision app keep its lines

Change the vision app alone: in your juniper-desk folder, copy describe_bag_photo.py to describe_try.py and open the
copy. At the end, add two lines: one that writes desk-chat's answer to a file named bag-for-tom.txt, and one that
prints "Saved bag-for-tom.txt". Save, run the copy on Hannah's backpack, media/bag-backpack.jpg, and open
bag-for-tom.txt. The screen to end on: bag-for-tom.txt open in your editor, holding desk-chat's short lines about
the navy backpack, the same lines the terminal printed above "Saved bag-for-tom.txt". Hint: draw_bag.py already
writes a file, on its line 21. A picture is written with "wb", and text with "w".

## Steps
1. In your `juniper-desk` folder, with the virtual environment on: `cp describe_bag_photo.py describe_try.py`
   (Windows Command Prompt: `copy describe_bag_photo.py describe_try.py`).
2. Open `describe_try.py` and go to the very end of the file (Ctrl+End; on a Mac, Cmd+Down): the cursor lands on
   the empty line 35, under the line that prints the tokens.
3. Type the two lines below, as lines 35 and 36, and press Enter after the second. Save.
4. Run `python describe_try.py media/bag-backpack.jpg`.
5. Open `bag-for-tom.txt` and read its lines against what the terminal printed.

`describe_bag_photo.py`, `sam-bag-for-tom.txt` and `drawn-bag.png` stay as they were. Keep `describe_try.py` and
`bag-for-tom.txt`, or delete them: the course doesn't use them again.

## Solution
Lines 33 to 36 of `describe_try.py`:

```python
print(response.output_text)
print("Tokens in the request:", response.usage.input_tokens)
open("bag-for-tom.txt", "w").write(response.output_text)
print("Saved bag-for-tom.txt")
```

Line 35 opens a new file for writing text (`"w"`) and writes into it the same answer that line 33 prints. Line 36
only tells you it happened. Run it again on another photo and the file is written over with the new lines.
desk-chat's wording can differ a little from one run to the next; what matters is that the file holds the lines
this run printed.

If the run stops, read the last line of the error, as in the lesson where you built the app: a wrong photo name
after the command is `FileNotFoundError`; a typing slip in your two lines is `SyntaxError`, with the line number.

## Extra
To take the chain all the way: copy `draw_bag.py` to `draw_try.py`. In the copy, change the file it reads on
line 13 to `bag-for-tom.txt`, and the picture's name on lines 21 and 22 from `drawn-bag.png` to
`drawn-backpack.png`, so your first drawing stays. Run it: it costs a cent or two. The picture it saves is
generated: a backpack that fits the words, not Hannah's own.
