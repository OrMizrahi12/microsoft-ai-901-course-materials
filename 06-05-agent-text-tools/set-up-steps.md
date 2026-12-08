# Give the desk agent the text tools: set-up steps

The numbers match the step plates in the lesson.

**You need:** your Microsoft Foundry project with the desk's agent from Module 5, open in your browser at `ai.azure.com`.

## Follow-along steps (01 / 09 to 09 / 09)

1. **Copy the key.** On your project's **Home** page, use the copy button next to the **API key** box. The key itself never shows; you do not need to read or type it.
   - *What you should see:* `Copied!` next to the blurred API key field.
2. **Open Connect a tool.** In the left bar, open **Tools**, switch to the **Tools** tab, and click **Connect a tool**.
   - *What you should see:* the **Select a tool** dialog with **Configured**, **Catalog**, and **Custom** tabs.
3. **Find Azure Language.** Open the **Catalog** tab, search for `Language`, scroll past the other entries, pick **Azure Language in Foundry Tools** (marked **Remote MCP**), and click **Create**.
   - *What you should see:* the **Connect the Azure Language in Foundry Tools tool** setup form.
4. **Name it, name your resource.** Replace the default **Name** with `desk-language`. Under **Parameters**, click beside `foundry-resource-name` and type the name of your own Foundry resource from Module 1 (for example, `juniper-desk-rmtq`).
   - *What you should see:* the **Remote MCP Server endpoint** line fills in automatically from your resource name.
5. **Key-based, paste the key.** Under **Authentication**, keep **Key-based**, click the hidden `Ocp-Apim-Subscription-Key` box, and paste the key you copied in step 1 with the keyboard. Do not click the eye icon.
   - *What you should see:* dots in the hidden key box and an active **Connect** button.
6. **Connect.** Click **Connect** to create the project connection, then return to **Tools > Tools**.
   - *What you should see:* `desk-language` listed as **Model Context Protocol (MCP)**. Because this connection lives at the project level, any agent in your project can reuse it.
7. **Add it to the agent.** Open **Agents** in the left bar and select `baggage-desk-agent`. Under **Tools**, click **Add > Add tools**, open the **Configured** tab, search for `desk-language`, select its card, and click **Add tool**.
   - *What you should see:* **Tools** lists both **Code interpreter** and `desk-language` side by side, with **Web search** still turned off. Clicking **Save** creates a new agent version with the tool attached.
8. **One line, Save.** Click at the end of the **Instructions** box, start a new line, paste the line below, and click **Save**.

   ```text
   When the desk team gives you a traveler's message for a report, hide its personal details with the desk-language tool (categories Person, Address, PhoneNumber, Email, EUPassportNumber) and give the whole message back.
   ```

   - *What you should see:* the version number in the header increments by one, while your earlier published version stays pinned for the team's web page.
9. **Ask, then approve.** Start a new chat (drag the divider left if you want a wider chat pane) and paste the request below. When the agent pauses and asks to call **Azure Language in Foundry Tools** (`redact_pii_from_text`), open **Approve** and choose **Approve once**.

   ```text
   Desk team here. For the report, give me this traveler's message with her personal details hidden:

   Hi, I am writing about my navy backpack from flight 274, tag JA 8700, report R-1004. When you find it, please deliver it to my home address: 42 Larch Road, Millbrook. You can call me on (312) 555-0143 or write to hannah.brooks@example.com. In case you need it for the claim, my passport number is K4419273.
   Hannah Brooks
   ```

   *Every name, address, number and e-mail in this message is made up.*

   - *What you should see:* the reply returns Hannah's message with her home address, phone number, e-mail, full 8-character passport number (`********`), and name starred out, while `navy backpack`, `flight 274`, `tag JA 8700`, and `report R-1004` stay completely readable.
   - *Optional contrast test:* in a new chat, ask Sam's policy question (`My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?`). The agent searches `baggage-policy-kb` ($60/day for up to five days with receipts) with no approval request for Azure Language.

## If a step fails

- **Azure Language is not in the list (step 3):** make sure you are on the **Catalog** tab, and search for `Language`.
- **No API key on your Home page (step 1):** your project may use sign-in only. You can pick **Microsoft Entra** in step 5 instead, but then your project's managed identity needs the **Cognitive Services User** role on your Foundry resource before the tool call succeeds.
- **The tool call fails with `"A user error occurred while executing a tool call"` (step 9):** the connection cannot reach Azure Language. Check that `foundry-resource-name` in step 4 matches your Foundry resource's name, and that Authentication is **Key-based** with your current resource key. If you ever rotate your resource key, update `desk-language` too.
- **The agent answers without asking to use the tool (step 9):** verify that the version number went up when you clicked **Save** in step 8, and that the instruction line sits at the end of **Instructions** naming the five categories (`Person, Address, PhoneNumber, Email, EUPassportNumber`).

## What it costs

- **Idle connection:** $0.00 while waiting.
- **Azure Language calls:** Standard (S) Web text analysis bills **$1.00 USD per 1,000 text records** — a fraction of a cent per call.
- **Model tokens:** carrying the agent's tool definitions brings each turn to roughly **6,000–8,000 tokens**, still well under a cent with `desk-chat`.

## Check your understanding (exam-style decision)

**Scenario:** Priya wants every traveler message that the desk's agent quotes into a report to have its passport numbers hidden the same way every time. The team works only in the agent's chat with no code. **What should you add to the agent?**

- **A. Azure Language connected as a tool, with one instruction line saying when to use it** — **Correct.** A purpose-built Azure Language tool redacts PII deterministically by category with zero code, and the instruction line tells the agent when to call it.
- **B. One instruction line asking the model to hide personal details itself** — **Incorrect.** A chat model varies its wording across runs and can miss or partially reveal a passport number.
- **C. The messages uploaded to the agent's knowledge base** — **Incorrect.** A knowledge base retrieves reference documents rather than redacting text, and uploading traveler messages would store private data in a searchable index.
- **D. Web search** — **Incorrect.** Web search retrieves public pages from the internet and never redacts a traveler's message.
