# 01-03 Where your project lives, what it costs, and how to delete it

In the last lesson you created one Foundry project, yet Azure's own website lists five things for it. In this lesson you find every piece you made, check what the desk has cost so far, and see why deleting a project alone leaves billing resources running — while deleting the resource group stops every charge cleanly.

## What to remember
- **Azure portal:** the website (`portal.azure.com`) that shows everything you have created in Azure, what it costs, and where to delete it.
- **Subscription:** the bill of your Azure account; everything you create is charged to one subscription.
- **Resource group:** a named box in Azure that holds things that belong together; delete the box and everything in it is gone. Ours is `rg-juniper-desk`.
- **Azure resource:** one thing you created in Azure that does work and can cost money.
- **Region:** the part of the world where the computers that run your Azure resource stand. Ours is **Sweden Central**.
- **Foundry resource:** the Azure resource that holds your Foundry projects and the models you deployed. Ours is `juniper-desk-` plus your four letters.

## Where your project lives
Everything from the last lesson sits inside one box, with your deployed model beside your project — not inside it:

```text
Your subscription (your Azure account's bill)
└── rg-juniper-desk  (Resource group · Sweden Central)
    ├── juniper-desk-xxxx  (Foundry resource — what Azure bills)
    │   ├── juniper-desk   (Foundry project — workspace)
    │   └── desk-chat      (Deployment — running copy of gpt-4.1-mini)
    └── Monitoring pieces added automatically with the project
        (logs store, monitoring view, and an alert rule)
```

Because `desk-chat` belongs to the Foundry resource rather than to the project, deleting `juniper-desk` alone leaves both `juniper-desk-xxxx` and `desk-chat` alive.

## The steps
The numbers match the plates in the video. When a plate appears, pause and do that step.

### Check your desk (safe, read-only)
1. Open `portal.azure.com` in your browser and sign in.
2. Click **Resource groups**, open `rg-juniper-desk`, and read the five rows inside it (`juniper-desk-xxxx`, `juniper-desk-xxxx/juniper-desk`, and the three monitoring pieces). Notice **Sweden Central** in the **Location** column.
3. Open `ai.azure.com` on your `juniper-desk` project, click **Monitor** in the left bar, and open the **Cost** tab. Read the latest billed cost, the total count of text in and out, and the note that billing data may be up to 24 hours behind.
4. Back in `portal.azure.com` on `rg-juniper-desk`, open **Cost Management** > **Cost analysis** in the side menu to see the accumulated total for every resource in the group.

### Practise deleting safely (optional — NEVER on `rg-juniper-desk`)
Keep `rg-juniper-desk` untouched: every later lesson builds on it. If you want to practise both deletes yourself, build a throwaway trial desk first under names you will never use again:

5. Create a trial desk the same way as the last lesson with these names:
   - Resource group: `rg-desk-trial` (Sweden Central)
   - Foundry resource: `desk-trial-` and four letters of your own
   - Foundry project: `desk-trial`
   - Deployment: `trial-chat` (`gpt-4.1-mini`, Custom settings, smallest rate; remove Web search and send one short test question)
6. In `portal.azure.com`, open `rg-desk-trial`, tick the project row (`desk-trial`), click **Delete**, type `delete`, and confirm. Wait a few seconds and click **Refresh**: four rows remain, including `desk-trial-xxxx`, and `trial-chat` is still deployed on it.
7. Still on `rg-desk-trial`'s **Overview**, click **Delete resource group**, type `rg-desk-trial`, click **Delete**, and confirm. Wait about a minute, then open **Resource groups**: `rg-desk-trial` is gone and `rg-juniper-desk` is intact.
8. Return to **Home** > **Foundry** > **Microsoft Foundry** (in the side menu) > **Manage deleted resources**. Tick `desk-trial-xxxx`, click **Purge**, confirm **Yes**, wait under a minute, and click **Refresh** to confirm the list is empty.

## What it costs
- `desk-chat` costs nothing while it waits; each question costs a fraction of a cent.
- The monitoring pieces Foundry added stay well inside their free monthly allowance for this desk.
- Later in the course you will add services that charge by the hour whether anyone uses them or not, which is why deleting a finished test's resource group matters.

## Your call: what stops every charge?
Alex finished a test inside its own resource group and wants every charge from it to stop. What should Alex delete?
- **A. The project in Foundry** — leaves the Foundry resource and its deployed copies running.
- **B. The deployment** — stops only one copy; the Foundry resource and monitoring pieces stay behind.
- **C. The Foundry resource** — removes the Foundry resource, yet leaves every other resource in the group, including any hourly service added later.
- **D. The resource group (correct)** — removes every Azure resource inside the box in one move so nothing forgotten keeps billing.

## Files
- `cleanup-checklist.md`: the clean-up steps for `rg-juniper-desk` to keep for the end of the course, plus the trial desk names for practice.

Juniper Air, its travelers and every message in the course are made up for the course.
