# What this lesson costs, and what to delete

Prices change: check them on the day you build. Figures below were read in Sweden Central when the lesson was recorded.

## What you made, and what it costs while nobody asks

| What | Where it lives | Cost while it waits | Cost when it works |
|---|---|---|---|
| `juniper-desk-search`, Azure AI Search on the **Free** tier | its own Azure resource in `rg-juniper-desk` | nothing | nothing |
| the knowledge base `baggage-policy-kb` and its source `baggage-policy` | inside `juniper-desk-search` | nothing | search planning stays within the search service's free monthly allowance at this size |
| the embedding model (`text-embedding-3-large`) that turned the policy into lists of numbers | a deployment in your Foundry resource | nothing | a fraction of a cent for the whole policy, and far less for each question |
| `desk-chat`, which answers and plans the searches | a deployment in your Foundry resource | nothing | a fraction of a cent for each question |

Keep all of these resources in place while you continue building the baggage desk.

## The one trap: a paid search service

Foundry's own **Create new resource** button offers only paid tiers (Serverless, Basic and up). A paid search service
bills **by the hour, whether anyone searches or not**: Basic was about `$75.14/month` (roughly `$2.50/day`, about
`$0.10/hour`) in Sweden Central.

If you made one by mistake:

1. Open the Azure portal, then **Resource groups** > `rg-juniper-desk`.
2. Open the search service whose tier is not Free.
3. Click **Delete** in its toolbar, and confirm.
4. Make a Free one as in the lesson (steps 2 to 4) and build the knowledge base on it (steps 5 to 8).

Do **not** delete the project (the search service stays and keeps billing) and do not delete the resource group
(it takes your model, your agent and your knowledge base with it).

## Only one Free search service

An Azure subscription can hold one search service on the Free tier. If the Free tier is not offered, you already
have one: use it, or delete it first. The Free tier holds up to 50 MB of storage, 25 MB of vector index quota, and
3 indexes, which is plenty for the baggage policy.
