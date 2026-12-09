# Your turn: one more traveler through your desk, then take it all down

Run Dale Prescott's case through your desk on your own, then follow the clean-up checklist. In your `juniper-desk`
folder, with the virtual environment on and signed in with `az login`: triage his message (inbox message 03), write
down his voicemail, describe the photo of his golf bag, and ask the agent one question for him. Then do the
clean-up checklist, steps 0 to 4. The screen to end on: the Azure portal's Resource groups page, refreshed, with no
`rg-juniper-desk` in it, and nothing in the Foundry resources' list of deleted resources. Hint: the group first,
then the purge, then `az logout`.

## Steps

1. `python triage_message.py inbox/03-dale-prescott.txt`
2. `python voicemail_to_text.py media/voicemail-dale.wav`
3. `python describe_bag_photo.py media/bag-golf.jpg`
4. `python ask_desk_agent.py`, and at the first `Sam:` prompt ask, for Dale:
   `My golf bag missed flight 417. What can I buy while I wait, and who decides what you pay?`
   At the second prompt, ask a follow-up of your own. (The prompt says `Sam:` because the app was written for Sam;
   the agent answers whoever asks.)
5. The clean-up checklist, steps 0 to 4.

## What you should see

- Step 1: Language English, his name hidden, a negative mood, a one-sentence summary.
- Step 2: his voicemail as text, with his tag number in it. The app's phrase list names JA 2340, so it should be
  written that way; a noisy gate behind him can still change a word or two, as it did in module 7.
- Step 3: short lines about a golf bag for Tom.
- Step 4: an answer from the baggage policy: essentials paid back up to a daily limit, against receipts, and a
  person on the desk team decides the payment.
- Clean-up: no `rg-juniper-desk` in Resource groups, an empty list of deleted Foundry resources, and `az account show`
  asking you to run `az login`.
