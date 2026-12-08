# Your turn: add a line to the triage app, alone

Change the triage app alone: in your `juniper-desk` folder, copy `triage_message.py` to `triage_try.py` and open the copy. On the blank line under the line that prints the hidden text, ask Azure Language's client for the key phrases of the hidden text, in the message's language, and print them on a line of their own that starts with `Keywords:`. Save, and run the copy on Sam's message, `inbox/01-sam-whitaker.txt`. The screen to end on: five lines for Sam's message — his language, his message with his name hidden, a `Keywords:` line that includes the yellow ribbon, his mood, and a one-line summary. Hint: the client's job for key phrases is `extract_key_phrases`, and it is used like `detect_language`: a list of texts in, a list of results out, and each result's `key_phrases` is a Python list.

## Steps

1. In your `juniper-desk` folder, with the virtual environment on:
   - macOS / Linux: `cp triage_message.py triage_try.py`
   - Windows Command Prompt: `copy triage_message.py triage_try.py`
2. Open `triage_try.py` and put the cursor on the blank line under `print(textwrap.fill("Hidden:    " + hidden, 72))` (line 36).
3. There, ask Azure Language for the key phrases of `hidden`, in the message's language, and print them on a line that starts with `Keywords:`. Save.
4. Run `python triage_try.py inbox/01-sam-whitaker.txt` and end on the five lines.

`triage_message.py` stays as it was. Keep `triage_try.py` or delete it: later lessons do not use it again.

## Solution

The six lines that go on the blank line (line 36), with a blank line before and after them:

```python
found = language_client.extract_key_phrases(
    [hidden],
    language=detected.iso6391_name,
)
keywords = found[0].key_phrases  # a Python list of phrases
print(textwrap.fill("Keywords:  " + ", ".join(keywords), 72))
```

Why there: the key phrases come from the hidden text, so no personal detail reaches the list, and the same client reuses the same address and sign-in. `", ".join(keywords)` joins the list into one line, with a comma between. If the run stops, read the last line of the error: it names the step that failed.
