# 03-02 Can it be trusted, do people know, who answers: reliability and safety, transparency, accountability

Asked when a delayed bag is declared lost, Juniper Air's desk assistant calmly answers "after 21 days". The airline's own baggage policy says five. Claire Dubois, still waiting for her bag, would wait weeks to claim, without knowing whether a person or a program told her. This lesson shows how the desk plans for an assistant that will sometimes be wrong, and who answers when it is.

## What to remember
- **Reliability and safety** asks *can it be trusted?* An AI system can be wrong, so it is tested, and it must not cause harm when it is wrong. The desk plans for that in three ways:
  - **Test it** with questions whose answers the desk already knows. That is how the 21 days was caught before any traveler read it.
  - **Filter what goes in and out.** A **content filter** blocks harmful text on its way into or out of a model. Foundry calls it a **guardrail**, and its default guardrail is on every deployment. It looks for four kinds of harm (hate, self-harm, sexual, violence) in the message and in the reply, and blocks one rated medium or worse. An angry message is none of these, so Dale's message was answered.
  - **Act alone only when sure.** A **confidence score** is a number that says how sure the system is of a result. Foundry shows it as a percentage; behind it is a number between 0 and 1. Diego's Spanish message was read at 100%; the three words "ok danke merci" were read as German at only 61%. A score says how sure, never how right: a sure reading can still be wrong. Under the desk's line, a person reads the message first.
- **Transparency** asks *do people know?* People are told that they are dealing with AI, what it does, and what it can't do. Foundry prints "AI-generated content may be incorrect" under every chat; Juniper Air's policy (8.2) says the online assistant can explain the policy and help with a report, and can't approve, promise or refuse a payment.
- **Accountability** asks *who answers?* People, never the AI, answer for what a system does. The assistant can't pay Claire back, say sorry and put it right, or change what it answers from. Juniper Air can, and its policy (8.1) says every payment is reviewed and signed by a person on the baggage desk team.

## The desk's rule sheet, rows 04 to 06
Rows 01 to 03 (fairness, inclusiveness, privacy and security) are in lesson 03-01. With these three, the sheet holds all six principles.

| Row | Principle · Question | The desk's rule |
| --- | --- | --- |
| 04 | **Reliability and safety** · Can it be trusted? | Tested and filtered; an unsure result goes to a person |
| 05 | **Transparency** · Do people know? | Says it's AI, what it answers from, and what it can't do |
| 06 | **Accountability** · Who answers? | A person on Rosa's team signs every payment, never the assistant |

## For the exam
When a case asks who is to blame for what an AI system did, the answer is never the AI: a person or an organization answers for it (**accountability**). A case that starts with a wrong answer is not automatically about reliability and safety: ask what the question is really about.

## Files
This lesson has nothing to install or run. The practice question is in `practice-question.md`.
