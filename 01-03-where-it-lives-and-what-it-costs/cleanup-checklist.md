# Clean-up checklist

> **Important: keep `rg-juniper-desk` until the end of the course.**
> Do not delete `rg-juniper-desk` after Lesson 3. Every later lesson builds on it, and the course's final lesson walks through deleting everything together.

## At the end of the course: remove `rg-juniper-desk`
Follow steps 7 and 8 from the lesson on your working desk when you are completely finished with the course:

- [ ] **Step 7 — Delete the resource group:**
  1. Open `portal.azure.com` and go to **Resource groups**.
  2. Open `rg-juniper-desk`.
  3. Click **Delete resource group** in the top toolbar.
  4. Type `rg-juniper-desk` to confirm, click **Delete**, and confirm the final warning.
  5. Wait about a minute, return to **Resource groups**, and check that `rg-juniper-desk` is gone.

- [ ] **Step 8 — Purge the deleted Foundry resource (optional, immediate):**
  1. In `portal.azure.com`, go to **Home** > **Foundry** > **Microsoft Foundry** (in the side menu) > **Manage deleted resources**.
  2. Tick `juniper-desk-xxxx` (your Foundry resource name).
  3. Click **Purge** and confirm **Yes**.
  4. Wait under a minute and click **Refresh** to confirm the list is empty.

### About the 48-hour hold
Azure keeps a deleted Foundry resource in **Manage deleted resources** for **48 hours** so you can bring it back if you deleted it by mistake. It costs nothing while it waits, though its name stays taken for those 48 hours unless you purge it right away.

---

## Optional practice now: throwaway trial desk names
To practise steps 5 to 8 right now without touching `rg-juniper-desk`, use these separate names and delete them when you finish:

- **Resource group:** `rg-desk-trial`
- **Region:** Sweden Central
- **Foundry resource:** `desk-trial-` plus four letters of your own
- **Foundry project:** `desk-trial`
- **Deployment:** `trial-chat` (`gpt-4.1-mini`, Custom settings)
