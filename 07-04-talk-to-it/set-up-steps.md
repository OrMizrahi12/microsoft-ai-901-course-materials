# Set-up steps: Talk to the desk's agent

Follow these seven numbered steps to match the lesson's plates. Everything runs in the browser, so Windows and macOS work the same way.

## Steps

1. **Step 01 / 07 — Switch Voice mode on.** Open `baggage-desk-agent` in Microsoft Foundry (**Build > Agents**). Under the model (`desk-chat`), switch **Voice mode** on. The **Configuration** pane opens onto its **Voice mode** section. If the pane does not open automatically, select the cog icon above the chat area.
2. **Step 02 / 07 — Check what hears and what speaks.** Under **Speech input**, confirm **Azure Speech** with **Auto-detect** switched on. Under **Speech output**, confirm the named neural voice (**Ava Dragon HD Latest**). Leave the remaining switches below off for now.
3. **Step 03 / 07 — Save.** Close the **Configuration** pane and select **Save**. The version mark advances by one (**version 9** to **version 10** if you followed every lesson). The published version (**version 7**) stays unchanged, so the team's live page keeps answering typed messages as before.
4. **Step 04 / 07 — Start a conversation.** Drag the divider left if you want more room in the chat pane, then select **Start**. If your browser asks for microphone access, choose **Allow while visiting the site**. The session connects in under two seconds, the call timer begins at **00:00**, and the microphone is open and listening.
5. **Step 05 / 07 — Ask out loud.** Ask one policy question from `questions-to-ask.md` and pause. The dot-ring lights up in purple and you hear the answer from `baggage-policy-kb` in Ava's voice.
6. **Step 06 / 07 — Captions on, ask a follow-up.** Select the closed captions (**CC**) button, then ask a follow-up question that refers back to the first turn. Both your spoken question and the agent's reply appear as live text while you hear the answer.
7. **Step 07 / 07 — End the call, read it.** Select **End** to close the live session. The written transcript of the entire conversation appears in the chat pane.

## When a step fails

- **Nothing happens while listening, or it stops hearing you after a few seconds.** Your browser may be using the "Default" microphone and letting go of it. In your browser's site settings for `ai.azure.com`, choose your microphone by its explicit device name, then select **Start** again.
- **The answer is about something you did not say.** Read what speech recognition wrote down in the transcript — the agent answered those written words. Ask again, a little closer to the microphone, in one clear sentence.
- **The version mark still reads version 9 after Save.** The toggle was not saved. Switch **Voice mode** on again and select **Save** before leaving the page.
- **A card asks you to approve a tool call.** You asked for something outside the baggage policy (such as hiding personal details with Azure Language). Deny the request and ask a question answered by the baggage rules.
