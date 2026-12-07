# Ground the agent in the baggage policy with Foundry IQ

This folder holds the files used to ground `baggage-desk-agent` in Juniper Air's baggage policy using Foundry IQ and Azure AI Search on the Free tier.

## Files in this folder

- `juniper-air-baggage-policy.pdf` — Juniper Air's baggage policy, uploaded into the knowledge source `baggage-policy`.
- `agent-instructions.txt` — the full updated instructions for `baggage-desk-agent`, ending with the knowledge line.
- `cost-note.md` — what each resource costs while idle and while working, and which single resource to delete if a paid search service was created by mistake.

## Follow-along steps (matching the step plates)

1. **Open Foundry IQ** — open `baggage-desk-agent` in Foundry, note the empty Knowledge section, then open **Knowledge** in the left sidebar.
2. **Create a search service** — in the Azure portal (`portal.azure.com`), open **Create a resource**, search for **AI Search**, pick **Azure AI Search**, choose `rg-juniper-desk`, name it `juniper-desk-search` (add two letters if taken), and pick **Sweden Central**.
3. **Pick the Free tier** — open **Change Pricing Tier**, select **Free** (`$0.00/mo`, one free search service per subscription), and click **Select**.
4. **Create it and check the tier** — open **Review + create**, confirm `juniper-desk-search` on **Free**, click **Create**, then open the service, fold **Essentials**, and check the **Usage** tab (`50 MB` storage, `25 MB` vector index quota).
5. **Connect it in Foundry** — back on Foundry's **Knowledge** page, pick `juniper-desk-search`, keep **Auth Type: API Key** (or if you choose **Project Managed Identity**, grant the project the **Search Index Data Reader** role on the search service), and click **Connect**.
6. **Create the knowledge base** — click **Create a knowledge base**, name it `baggage-policy-kb`, paste the description below, leave **Output mode** on **Extractive data**, open **Improve retrieval**, choose `desk-chat` as the chat completions model, set **Retrieval reasoning effort** to **Low**, and paste the retrieval instructions below.
7. **Upload the policy** — under **Knowledge sources**, click **Upload files**, pick `juniper-air-baggage-policy.pdf`, name the source `baggage-policy`, confirm the embedding model (`text-embedding-3-large`), and click **Create**.
8. **Save the knowledge base** — once `baggage-policy` shows `1 file` and **Active**, click **Save knowledge base**.
9. **Use it in the agent** — click **Use in an agent** and choose `baggage-desk-agent`. Confirm `baggage-policy-kb` appears under **Knowledge**.
10. **Ask Sam's question** — widen the chat pane and paste Sam's question:
    `My bag did not arrive on flight 417 on Friday evening. Where is it, and what can I buy until it comes?`
    Send it and observe that the agent skips the knowledge base until its instructions tell it to look there.
11. **Add one line and save** — append the knowledge line below to the end of **Instructions** (full text in `agent-instructions.txt`) and click **Save**.
12. **Ask again** — start a new chat, send Sam's exact same question, confirm the `$60 a day / up to five days` answer with its citation marker and `kb-baggage-policy-kb` step, and open **Traces** to inspect the MCP knowledge base and Python tool calls.
13. **Publish the newest version** — open the **Publish** menu at the top right, open **Active version**, and select your newest saved version.
14. **Ask on the team's page** — open the team's chat page for `baggage-desk-agent` and send Sam's question to verify the grounded answer and citation marker there too.
15. **Check the tier** — in the Azure portal, open `rg-juniper-desk` (confirm no extra storage account was added), open `juniper-desk-search`, fold **Essentials**, and confirm the **Usage** tab stays on **Free**.

## Texts pasted in the lesson

### Knowledge base description (`baggage-policy-kb`)

```text
Juniper Air's baggage policy, for the baggage desk's agent.
```

### Retrieval instructions (`baggage-policy-kb`)

```text
Use the baggage-policy source for every question about Juniper Air's baggage rules: delays, essentials, receipts, lost and damaged bags, and claims.
```

### Knowledge line appended to `baggage-desk-agent` instructions

```text
For every question about bags, money or claims, search the baggage policy in your knowledge base first, and name the policy in your answer.
```

The complete updated instructions (including the desk rules and open-reports lines) are in `agent-instructions.txt`.

## Optional Managed Identity role

If you connect the Foundry project to Azure AI Search with **Project Managed Identity** instead of **API Key**, grant the project's managed identity the **Search Index Data Reader** role on your search service so policy lookups do not fail with `Forbidden`.
