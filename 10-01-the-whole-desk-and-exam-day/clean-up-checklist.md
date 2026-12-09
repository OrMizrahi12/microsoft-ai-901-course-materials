# Clean-up checklist: take the desk off your Azure account

Do this once you have finished with the desk: after the last lesson you want to follow along with, and after
anything you want to try on your own. Deleting cannot be undone. Your code, the case files and anything the apps
saved (the drawing, the spoken update) are on your own computer and stay there.

Everything the course made on Azure sits in one resource group, `rg-juniper-desk`. That is why step 1 removes almost
all of it at once, and why you delete the group, not the project: deleting only the project would leave the Foundry
resource, its deployments and the search service in the group.

## 0. Look before you delete

Where: Foundry (ai.azure.com), your project `juniper-desk`.

- The list of deployments: `desk-chat`, `desk-image`, `desk-fields`, `desk-fields-mini`, `desk-embed` (plus `text-embedding-3-large` if Foundry created one automatically when you built the knowledge base in module 5, making six in the course recording).
- The list of agents: `baggage-desk-agent` (every version) and `night-line`.

You don't delete them one by one: they all go with step 1. Look so you know what is about to go.

## 1. Delete the resource group

Where: the Azure portal (portal.azure.com) > Resource groups > `rg-juniper-desk` > Delete resource group. Type the
group's name in the box, leave "Apply force delete" unticked, and choose Delete. It takes a few minutes.

What goes with it:

| What | Its name in the course | Made in module |
|---|---|---|
| Foundry resource | `juniper-desk-` and four letters of your own | 1 |
| Foundry project | `juniper-desk`, inside the Foundry resource | 1 |
| Chat deployment | `desk-chat` | 1 |
| Image deployment | `desk-image` | 8 |
| Deployments for document fields and search | `desk-fields`, `desk-fields-mini`, `desk-embed` (and Content Understanding's model defaults that point at them), plus `text-embedding-3-large` if Foundry added it in module 5 | 5, 9 |
| Agents | `baggage-desk-agent` (all versions), `night-line` | 5, 7 |
| The project's link to Azure Language | `desk-language` (it holds key 1) | 6 |
| Analyzers | `juniper_tag`, `juniper_receipt`, `juniper_voicemail`, `juniper_foundbag` | 9 |
| The resource's two keys | key 1 and key 2 | 1 |
| Search service | `juniper-desk-search` (Free) | 5 |
| Knowledge base and its source | `baggage-policy-kb`, `baggage-policy` | 5 |
| Monitoring Foundry added | Application Insights, a Log Analytics workspace, an alert's action group | 1 |

How to check it's gone:
- The notification at the top of the portal says the group was deleted.
- Resource groups (choose Refresh): `rg-juniper-desk` is no longer in the list.

If the delete fails: open the group and see what is left. Delete that resource on its own (tick its row, Delete,
type what the pane asks), then delete the group again. If a Foundry resource refuses, delete its deployments in
Foundry first, then try again.

## 2. Purge the Foundry resource

Where: the Azure portal > the list of Foundry resources (search for "Foundry" in the bar at the top) > Manage deleted
resources. Pick your subscription and `juniper-desk-` with your four letters, then Purge.

Why: Azure keeps a deleted Foundry resource for 48 hours so it can be brought back. It costs nothing while it waits,
but its name stays taken. Purging deletes it for good now.

How to check it's gone: the list of deleted resources is empty.

## 3. Anything you made on your own

Look at the Resource groups list once more. Delete any other group you made while following the course, the same
way as step 1: for example the practice desk of module 1 (`rg-desk-trial`), if you made one and kept it, or a group
made for your own tests. Then purge its Foundry resource as in step 2.

Things made inside `rg-juniper-desk` already went with step 1, even ones the lessons didn't make (an extra
deployment, a video deployment, an agent of your own).

If you copied key 1 anywhere else (another account on your computer, another computer, a note), delete that copy.
It stopped working in step 1 anyway.

## 4. Your computer

In your `juniper-desk` folder:

- Sign the Azure CLI out: `az logout`.
  How to check: `az account show` now asks you to run `az login`.
- Delete `.env`. The addresses and the key in it open nothing now, because the resource that checked them is gone;
  deleting it means no copy of it travels.
- Keep the rest of the folder, or delete it. The code is yours, and it's a good record of what you built.

## 5. A day later

Azure's cost data arrives up to a day late. A day after step 1, your subscription's cost page shows no new charges
for anything of the desk. An Azure subscription with nothing in it costs nothing: keep it for practice, or cancel it
on its own page in the Azure portal if you no longer want it.
