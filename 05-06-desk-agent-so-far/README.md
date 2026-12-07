# 05-06 The desk agent so far, and exam practice for module 5

Your baggage desk agent (`baggage-desk-agent`) now brings four parts together in one Foundry project: your deployed model (`desk-chat`), the desk's instructions with the rule telling it when to search the policy, Code Interpreter attached to `open-reports.csv`, and your Foundry IQ knowledge base (`baggage-policy-kb`) holding Juniper Air's baggage policy. Your client app (`ask_desk_agent.py`) calls the agent by name using your Microsoft Entra ID sign-in (`DefaultAzureCredential`) and keeps multi-turn context through one conversation ID.

## What to remember: one agent, four parts
- **Model (`desk-chat`).** Writes every reply and decides, for each message, which tools to call.
- **Instructions.** Carry the desk's standing rules and explicitly direct the agent to count from `open-reports.csv` with code and to answer baggage policy rules from its knowledge base. Attaching a knowledge base without telling the agent when to look leaves it unused.
- **Tools (`Code Interpreter` + `open-reports.csv`).** Runs small Python programs on attached files to return exact counts instead of guessing.
- **Knowledge (`baggage-policy-kb`).** Grounds replies through retrieval-augmented generation (RAG): the policy PDF was chunked and indexed once in Azure AI Search ahead of any question; for each question, vector search retrieves matching passages and passes them with the prompt while leaving the model itself unchanged.
- **Reading the run.** Testing an agent means inspecting its tool steps and citations — a plausible dollar figure alone never proves the agent searched the policy.
- **Calling from code.** Your app connects to the Foundry project endpoint with Microsoft Entra ID (`DefaultAzureCredential` + `az login`), requests a client tied to `baggage-desk-agent` by name, and sends only the traveler's question plus the conversation ID.

## Your turn: build a grounded agent, alone

Build a grounded agent alone: in your own Foundry project, create a new agent named `desk-try-agent`. Give it `desk-chat` as its model, remove Web search, paste the desk's instructions with the line that tells it to answer the rules from the baggage policy in its knowledge base, add the knowledge base `baggage-policy-kb` you made earlier, and save. Then ask it: `How long do I have to send you my receipts?` **The screen to end on:** `desk-try-agent`'s chat with a knowledge step above a reply that says the receipts are due within 30 days of the day the bag is returned or declared lost, and a marker that names `juniper-air-baggage-policy.pdf`. Then delete `desk-try-agent`.

### Steps (the same numbers as the video's plates)

1. In your project, open **Agents**, choose **New agent**, select **Build an agent**, name it `desk-try-agent`, and click **Create**.
2. **Model:** pick `desk-chat`. Under **Tools**, if **Web search** is attached, open its menu and remove it.
3. **Instructions:** paste the text of `desk-try-instructions.txt` (the desk's instructions, ending with the line that tells the agent to answer rules from the baggage policy in its knowledge base).
4. **Knowledge:** expand **Knowledge**, click **Add**, pick `baggage-policy-kb` from your existing knowledge bases, and click **Save**.
5. Widen the chat pane if helpful, start a new chat, and send: `How long do I have to send you my receipts?` End on the reply showing the knowledge step, the 30-day rule, and the policy citation.
6. Return to the **Agents** list and delete `desk-try-agent`. `baggage-desk-agent` and `baggage-policy-kb` stay intact in your project.

Use the knowledge base you already have. The Free tier of Azure AI Search holds only a few indexes and limited storage, and this task needs nothing new on it. If your reply shows no knowledge step, confirm that the last line of `desk-try-instructions.txt` is present and that you clicked **Save** before asking.

## Files
- `desk-try-instructions.txt`: the instructions to paste in step 3.
- `practice-questions.md`: five exam-style practice questions for Module 5, with every option explained.
