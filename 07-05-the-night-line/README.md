# Lesson 07-05: Set up the night line — a voice agent that knows when to listen

Build and tune `night-line`, an overnight voice agent in Microsoft Foundry that answers baggage policy questions by phone, waits through a caller's mid-sentence pause, and fills lookup silence with an interim response.

## Files in this folder
- [`night-line-instructions.md`](night-line-instructions.md) — The five-part instructions written for a caller listening by phone (paste directly into the Instructions box).
- [`settings-card.md`](settings-card.md) — Quick reference of every `night-line` setting (Version 5) and the "When a call goes wrong" troubleshooting checklist.

## Follow-along steps (Steps 1–9)

1. **Create a Voice agent:** In Microsoft Foundry (`Build > Agents`), select **New agent > Build an agent**. Name it `night-line`, choose **Voice** under **Interaction mode** (this cannot be changed after creation), paste the overnight goal, and select **Create agent and open playground** (Version 1).
2. **Paste instructions written for the ear:** Open **Instructions**, select all of the generated template, and paste [`night-line-instructions.md`](night-line-instructions.md). Keep replies to one or two short sentences, one question at a time, numbers spoken one character at a time, and keep the guardrail that a person on the baggage desk team decides every payment.
3. **Attach knowledge:** Under **Knowledge**, select **Add** and attach `baggage-policy-kb` so policy answers come from Juniper Air's baggage policy.
4. **Set a short fixed greeting:** Under **Greeting**, choose **Fixed message** and paste:
   `Juniper Air's night baggage line. I'm an automated assistant. How can I help with your bag?`
   Keep greetings brief — nothing the caller says counts until the greeting finishes.
5. **Keep the voice setting:** Under **Voice**, keep **Ava** (`Ava Dragon HD Latest`) at normal speed. The voice controls how answers sound; Instructions control how short they stay.
6. **Save Version 2:** Select **Save**. Every save creates a new agent version, and a voice session always runs the latest saved version.
7. **Start a voice session and test Call A:** Select **Start voice session**, wait for the greeting to finish, and ask what essentials you can buy while waiting for a delayed bag. Confirm the policy details ($60/day for up to five days with receipts, reviewed by a person on the desk team) and notice the brief pause while it checks the policy.
8. **Compare Turn detection (Azure semantic vs. Basic):** Test a mid-sentence pause before reading a bag tag number (`JA 4829`) under the default **Azure semantic** turn detection (waits through the pause). Then open **Advanced settings**, switch **Automatic turn detection** to **Basic**, set **Silence duration** to `0.5` s (`500 ms`), choose **Select** and **Save**, and test the same pause again to hear how counting silence splits the caller's turn.
9. **Restore Azure semantic and enable Interim response (Version 5):** Open **Advanced settings**, switch turn detection back to **Azure semantic**, and under **Conversational behavior** turn **Interim response** on. Choose **Static messages**, enter `"One moment, I'm checking the policy."` (fill all three message boxes if shown so no empty slot is chosen), keep **Response threshold** at `500 ms`, choose **Select**, and **Save** Version 5. Test the policy question again to hear the interim line fill the lookup wait.

## Pricing snapshot (Sweden Central, checked 2026-12-08)

Official Azure Speech Voice Live pay-as-you-go rates in **Sweden Central**:

| Tier | Standard Speech Audio In / Out (per 1K tokens) | LLM Audio In / Out (per 1K tokens) | Idle cost |
|---|---:|---:|---:|
| Voice Live API Pro (managed `gpt-realtime` tier) | $0.017 / $0.031 | $0.032 / $0.064 | $0.00 / hour |
| Voice Live API Standard | $0.015 / $0.026 | $0.011 / $0.022 | $0.00 / hour |
| Voice Live BYO (bring-your-own agent/model) | $0.0125 / $0.023 | Model billed separately | $0.00 / hour |

*Note: No separate model deployment is created for a Voice agent, so keeping `night-line` saved incurs $0.00/hour while idle. Check the current [Azure Speech pricing page](https://azure.microsoft.com/pricing/details/cognitive-services/speech-services/) for your region.*

## Practice decision question

> **Scenario:** Callers to the night line stop mid-sentence to find their tag number, and the agent starts answering before they read it out. Its turn detection is set to **Basic**. What do you change first?
>
> - **A.** Change turn detection to **Azure semantic**, or use a longer silence duration.
> - **B.** Turn on an interim response.
> - **C.** Pick a slower voice.
> - **D.** Add `"never interrupt"` to the instructions.

<details>
<summary>Answer and explanation</summary>

**Correct answer: A.**

- **A (Correct):** Turn detection controls when the agent decides the caller has finished speaking. **Azure semantic** judges by meaning so an unfinished sentence stays open; if you stay on **Basic**, a longer silence duration gives callers more room to pause.
- **B (Why not):** An interim response fills the *agent's* wait while it works on a lookup after the caller finishes. Here the agent is jumping in too early — adding a filler line would only speak sooner. *(Flip the rule: when dead air happens after the caller finishes while a tool runs, B is the right fix.)*
- **C (Why not):** Voice choice and playback speed only change how the reply sounds once it starts, never when the agent takes its turn.
- **D (Why not):** Instructions shape what the agent says *after* it receives the turn; turn detection runs first to decide when the turn ends.

</details>
