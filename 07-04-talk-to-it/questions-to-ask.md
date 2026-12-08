# Questions to ask aloud and practice decision

## Six baggage-policy questions to ask aloud

Each question below is answered by `baggage-policy-kb`, so the agent looks in its knowledge base and does not need another tool. Say one question at a time and wait for the spoken reply to finish before asking the next.

1. What can I buy while my bag is missing, and how much do you pay back?
2. And what if you never find it? *(Ask right after question 1 to test multi-turn memory.)*
3. How long do you look for my bag?
4. Do I need to keep my receipts?
5. Is a phone charger an essential?
6. Will you bring the bag to me when you find it?

> **Note:** Do not ask the agent by voice to hide personal details from a message. That job calls the `desk-language` tool, which pauses to ask for human approval before every call.

---

## Practice decision question

**Scenario:** Rosa wants Juniper Air's night line to answer travelers out loud from ten at night to six in the morning. She wants to use the desk's existing agent (`baggage-desk-agent`) and its baggage policy in a live spoken conversation.

**Question:** What should Alex do?

- **Option A:** Switch on Voice mode for `baggage-desk-agent` and save it.
- **Option B:** Add Azure Speech to the agent's tools.
- **Option C:** Record the night's calls and run batch transcription every morning.
- **Option D:** Replace `desk-chat` with a multimodal model that takes sound.

### Answer and explanations

**Correct answer: Option A — Switch on Voice mode for `baggage-desk-agent` and save it.**

- **Why Option A is right:** Voice Live wraps speech recognition (Speech input) and speech synthesis (Speech output) around the existing agent while leaving `desk-chat`, its instructions, its tools, and `baggage-policy-kb` intact. Saving stores the setting in a new agent version so callers can talk live and hear grounded policy answers.
- **Why Option B is wrong:** An agent tool is something the agent decides whether to call midway through a run (like Code Interpreter or Azure Language). Hearing the caller and speaking the reply happen on every turn, before and after the model runs, which is what Voice mode / Voice Live provides.
- **Why Option C is wrong:** Batch transcription processes recorded files later as one job the next morning, so a traveler calling at midnight gets no live answer.
- **Why Option D is wrong:** Replacing `desk-chat` is unnecessary. Voice Live already converts the caller's speech into text for `desk-chat` and reads its text reply back out in Ava's voice, keeping the existing agent and policy working unchanged.
