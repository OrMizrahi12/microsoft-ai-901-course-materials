# Your turn: answer Sam out loud, alone

Change the speech app alone: in your `juniper-desk` folder, copy `speak_update.py` to `speak_try.py` and open the copy. Make it save its sound to `update-sam.wav` instead of `update-dale.wav`, and replace the desk's words to Dale with the desk's reply to Sam below. The file name appears twice: where the sound is saved, and in the line that prints `"Saved"`. Save, run the copy, and open `update-sam.wav`.

**The screen to end on:** `update-sam.wav` open in your player, and the desk's reply to Sam heard in the desk's voice (Ava), with his report R 1001, his tag JA 4829, and the 60 dollars a day said right.

**Hint:** only words change. The settings, the voice, and the call stay as they are.

The desk's reply to Sam:

> Hello Sam, this is the Juniper Air baggage desk, answering your voicemail about report R 1001. We're still looking for your bag, tag J A 4829. Until it arrives, you can buy what you need, up to 60 dollars a day for up to five days. Please keep your receipts.

## Steps

1. In your `juniper-desk` folder, with the virtual environment active:
   `cp speak_update.py speak_try.py`
   (Windows Command Prompt: `copy speak_update.py speak_try.py`).
2. Open `speak_try.py`. On line 12, where the sound is saved, change `update-dale.wav` to `update-sam.wav`.
3. Replace the three lines of the desk's words to Dale (lines 19 to 21, between `update = (` and `)`) with the four lines below. Notice the space between `J` and `A` in `J A 4829` so Ava pronounces both letters cleanly.
4. In the line that prints `Saved` (line 27 now), change `update-dale.wav` to `update-sam.wav` too. Save.
5. Run `python speak_try.py`, then open `update-sam.wav` and play it.

`speak_update.py` and `update-dale.wav` stay as they were. Keep `speak_try.py` and `update-sam.wav`, or delete them: the course doesn't use them again.

## Solution

Lines 18 to 23 of `speak_try.py`:

```python
update = (
    "Hello Sam, this is the Juniper Air baggage desk, answering your "
    "voicemail about report R 1001. We're still looking for your bag, "
    "tag J A 4829. Until it arrives, you can buy what you need, up to 60 "
    "dollars a day for up to five days. Please keep your receipts."
)
```

Line 12:

```python
audio_config = speechsdk.audio.AudioOutputConfig(filename="update-sam.wav")
```

Line 27:

```python
    print(f"Saved update-sam.wav ({seconds:.1f} seconds of speech)")
```

Why both file names: line 12 decides where the sound goes; line 27 only tells you. Change one and not the other, and the program would save Sam's answer over Dale's, or tell you about a file it never made.
If the run stops, read the line after `Error:`, as in the lesson where you built the app: it names the step.
