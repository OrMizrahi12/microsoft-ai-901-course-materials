# 05-02 Create and test an agent in the Foundry portal

After the storm weekend, 312 baggage reports are open. Every morning Rosa's two people need to find the bags still searching on day five, because after day five Juniper Air pays for an unmatched bag. In this lesson you build `baggage-desk-agent` in Microsoft Foundry, attach Code Interpreter and the open reports file, inspect saved versions, and publish version 3 for the team.

## What to remember
- **Code Interpreter:** an agent tool that writes and runs small programs, for example to count or add up numbers in a file.
- **agent version:** a saved copy of the whole agent — its model, instructions, tools, and attached files — that you can open again at any time.
- **published agent:** one saved version of an agent given a fixed web address, so apps and people can use it outside the page where it was built.

## Before step 1
You need the `juniper-desk` Foundry project with the `desk-chat` deployment from earlier lessons, plus `agent-instructions.txt` and `open-reports.csv` from this folder.

## The steps
The numbers match the step plates in the video. Pause at each plate and do the same in your own project.

1. **Open Agents:** On your `juniper-desk` project page at `ai.azure.com`, click **Agents** in the left sidebar, then click **New agent**. *(If Foundry shows a one-time set-up screen for agents first, follow it — it asks once per project.)*
2. **Name and create:** Choose **Build an agent**. Replace the random name with `baggage-desk-agent`, leave Interaction mode on **Text**, and click **Create**. *(Creation takes about 12 seconds and saves version 1 automatically.)*
3. **Pick desk-chat:** Open the **Model** picker and choose your deployment `desk-chat` instead of `model-router`. *(If `desk-chat` is not listed, check that you are in `juniper-desk` or pick the name you gave your chat deployment.)*
4. **Paste the instructions:** Click into the **Instructions** box and paste the full contents of `agent-instructions.txt` (the desk's system prompt plus the two lines for staff questions about `open-reports.csv`).
5. **Remove web search:** Under **Tools**, open the menu on **Web search** (`...`) and click **Remove** so answers come only from Juniper Air's rules and files.
6. **Test as a traveler:** Paste Sam's first question into the chat and send it:
   `My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?`
   Confirm the agent asks for his report number or bag tag number and leaves payment decisions to the team.
7. **Save (version 2):** Click **Save**. The version mark moves from `Version: 1` to `Version: 2`, and the chat clears. *(If Save is greyed out, nothing has changed since the last save.)*
8. **Add Code Interpreter:** Under **Tools**, click **Add** and choose **Code interpreter**.
9. **Attach the reports:** Open the **Code interpreter** menu (`...`), click **Edit**, browse to `open-reports.csv` from this folder, wait for **Success**, and click **Attach**. *(If the file is refused, use the original `.csv` from this folder rather than one re-saved by a spreadsheet app.)*
10. **Ask the team's question:** Type and send:
    `How many reports are still searching on day five?`
    Look for the code step above the reply (Output `24`) and the answer: **24** reports still searching on day five. *(If you get a number with no code step, ask again in a new chat.)*
11. **Save (version 3):** Click **Save** again so the version mark moves to `Version: 3`, keeping Code Interpreter and `open-reports.csv` with the agent.
12. **Open version 2:** Open the **Version** menu, pick **Version 2**, and ask the same day-five question in a new chat. Confirm there is no code step and no count from the file — a saved version brings back the whole agent as it was saved. Switch back to **Version 3**.
13. **Publish version 3:** Click **Publish**, open **Active version**, and choose **Version 3** under **Use a specific version** so later saves do not change what the team gets until you decide. *(If Publish is refused, your account needs a project role that permits publishing.)*
14. **Read the details:** Open **Publish** → **Details**. Confirm **Status** is **Running**, **Active version** is **Version 3**, and locate the agent's fixed endpoint address under **Endpoints**.
15. **Use the published agent:** Open **Publish** → **Preview web app**, and ask a new question:
    `How many open reports are from flight 417?`
    Confirm the code step runs on the same file and returns **37**.

## Check your counts
In `open-reports.csv` (312 total rows):
- Reports with `days_open == 5` and `status == searching`: **24** (out of 28 total on day five)
- Reports with `flight == 417`: **37**

## Files in this folder
- `agent-instructions.txt`: the exact instructions pasted into `baggage-desk-agent` at step 4.
- `open-reports.csv`: the 312 open baggage reports attached to Code Interpreter at step 9.

Juniper Air, its travelers, and every report in this folder are made up for the course.
