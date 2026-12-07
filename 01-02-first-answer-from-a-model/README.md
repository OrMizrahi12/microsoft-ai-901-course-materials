# 01-02 Get your first answer from a model on Azure

Alex owes Rosa a first working tool, and Sam's question is one of 312 open reports. In this lesson you get an AI of your own on Azure to answer that question, in the browser, with nothing to install. Every app the desk gets later sends its questions to the copy you make today.

## What to remember
- **Microsoft Foundry:** Azure's website for AI (ai.azure.com), where you find AI programs, try them and build AI apps.
- **Foundry project:** one place in Foundry that keeps a piece of work together. Ours is `juniper-desk`.
- **Model:** a program that has learned from a very large number of examples, so it can answer input it has never seen. Ours is `gpt-4.1-mini`; the model keeps the name its maker gave it.
- **Deployment:** your own running copy of a model, waiting for your questions, under a name you choose. Ours is `desk-chat`.
- **Playground:** the page in Foundry where you type to a deployed model and read its answer.

## Before step 1
You need an Azure account. Making one is a one-time job you do on your own; see `account-checklist.md`.

## The steps
The numbers match the plates in the video. When a plate appears, pause and do that step.

1. Open ai.azure.com in your browser and sign in.
2. Click **Create project**. Under **Advanced options**, look at the **Resource group** line: it offers only groups that already exist, not a new one.
3. Click its link **Create new resource group**. It opens Azure's main website. Name the group `rg-juniper-desk`, choose **(Europe) Sweden Central**, then **Review + create** and **Create**. Wait for "Resource group created".
4. Back in Foundry, close the form and open it again, because it reads its list of groups when it opens. Fill it in:
   - Project name: `juniper-desk`
   - Foundry resource: `juniper-desk-` and four letters of your own (the name must be unique on Azure)
   - Region: Sweden Central
   - Resource group: `rg-juniper-desk`
5. Click **Create**. It takes about a minute. When it says All set, click **Let's go**.
6. On the project's home, click **View deployments**, then **Deploy** and **Deploy a base model**. Search for `gpt-4.1-mini` and open it.
7. Click **Deploy** and choose **Custom settings**.
8. Clear the proposed name, type `desk-chat`, leave every other setting as it is, and click **Deploy**.
9. In the playground, a Web search tool is already attached. Open its menu (⋮) and click **Remove**.
10. Paste Sam's question from `sam-first-question.txt` into the message box and send it.
11. In the same chat, ask for a short draft: `Write a short reply asking Sam for his bag tag.`

The playground does not keep what you did there. If you leave or reload the page, the Web search tool comes back and the chat is gone: remove the tool again before you send.

## Your call: Default or Custom settings?
At step 7, Deploy offers two choices.
- **Default settings** names the copy after the model itself, and takes half of all the work your account may do each minute, leaving only half for every other copy you make later.
- **Custom settings** lets you choose the name, and you can leave everything else as it is. That is why step 7 is Custom settings.

## What the answer shows
In about two seconds the copy answers, with `desk-chat` and the time under the answer. It suggests things Sam can buy and asks for his details, even which airline he flew with, because it has nothing of Juniper Air's. In the first lesson the desk's assistant answered the same question with an amount a day and the policy as its source. This copy knows only what it learned before today, so any amount it gave Sam would be a guess. What it can already do for the desk is write: a draft reply in seconds.

## What it costs
While `desk-chat` waits, it costs nothing; each question costs a fraction of a cent (Azure price list, read 6 Dec 2026). The course is planned to cost a few dollars at most. Keep `juniper-desk`, `rg-juniper-desk` and `desk-chat`: the next lessons use them, and module 1 shows how to delete everything you create.

## Files
- `account-checklist.md`: what making an Azure account asks for, and what to do if Azure refuses step 8.
- `sam-first-question.txt`: the question you paste at step 10.

Juniper Air, its travelers and every message in the course are made up for the course.
