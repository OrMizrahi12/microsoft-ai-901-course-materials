# Deployment options card

A deployment is your own named copy of a model in a Microsoft Foundry project. Its settings are in the deployment form (Deploy > Custom settings) and, for a deployment that already exists, in its Edit panel.

## The four settings
| Setting | Who chooses it | What it decides | desk-chat |
|---|---|---|---|
| Deployment name | You | The name your deployment answers to. The model keeps the name its maker gave it. A deployment's name can't be changed later. | desk-chat |
| Model version | The model's maker | The exact release of the model the deployment runs. The upgrade policy says what happens when a newer version becomes the default. | gpt-4.1-mini, version 2025-04-14, "Upgrade once new default version becomes available" |
| Deployment type | You | Where in the world the requests are handled, and how | Global Standard |
| Tokens per minute | You | How many tokens the deployment may handle in a minute (what goes in and what comes out) | 250,000 at first; 10,000 after this lesson |

## The deployment types
For gpt-4.1-mini in Sweden Central the form offered nine types (as shown on the recording day; the list depends on the model and the region).

The first word says **where** requests may be handled:
- **Global**: anywhere in the world (the data stays stored in your resource's geography).
- **Data Zone**: inside a zone such as Europe.
- **Standard** alone (and **Regional**): inside your resource's own geography.

The second word says **how**:
- **Standard**: pay per call; each answer comes back while you wait.
- **Batch**: for a pile of work nobody waits for. The form: "not latency sensitive and can be completed within hours", "50% less cost than Global Standard for a 24-hour target turnaround".
- **Provisioned Throughput**: capacity reserved ahead. The form: "Real-time scoring for large consistent volume."

| Type | The form's own words (shortened) |
|---|---|
| Global Standard | Pay per API call with the highest rate limits |
| Data Zone Standard | Pay per API call with higher rate limits |
| Standard | Pay per API call with lower rate limits; best for intermittent workloads with low to medium volume |
| Developer | An affordable way to evaluate new models for a finite time |
| Global Batch | Lower-cost option for work that is not latency sensitive; 24-hour target turnaround |
| Data Zone Batch | The same, inside the data zone |
| Global Provisioned Throughput | Real-time scoring for large consistent volume; the highest commitments and limits |
| Data Zone Provisioned Throughput | The same, inside the data zone; higher commitments and limits |
| Regional Provisioned Throughput | The same, inside your resource's geography |

## The rule for the type
If someone waits for each answer, pick a **Standard** type, because Batch may take hours to answer. A pile that nobody waits for is what **Batch** is for. A heavy load that arrives all day, every day, with capacity reserved ahead, is what **Provisioned Throughput** is for.

## The limit
- **Tokens per minute**: the tokens a deployment may handle in a minute.
- The tokens set the requests: one request a minute for every 1,000 tokens a minute (desk-chat: 250,000 tokens and 250 requests; 10,000 tokens and 10 requests).
- **Rate limit**: those two numbers together, the most work the deployment accepts in a minute.
- Every deployment takes its limit out of the account's total for that model in that region (5,000,000 tokens a minute for gpt-4.1-mini on the recording day). What a deployment doesn't hold stays free for the next one.
- **Throttling**: past the limit, the next request is turned away, not queued. In the playground it shows as "too_many_requests: Model deployment rate limit exceeded". About a minute later the same request is answered again.

## What the lesson's runs showed
desk-tiny, a second deployment of gpt-4.1-mini made with 1,000 tokens a minute (1 request a minute):

| Send | Result |
|---|---|
| 1 | Answered, 224 tokens |
| 2, right away | Answered, 299 tokens |
| 3, inside the same minute | Refused: request rate limit exceeded |
| 4, about a minute later | Answered, 369 tokens |

In our tries, two to four sends got through before the first refusal: Azure doesn't refuse at the exact count. The limit belonged to desk-tiny alone; desk-chat never noticed.

## Setting a limit for your busiest minute
1. Count the requests in the busiest minute: 2 people x about 3 messages = about 6 requests.
2. Count the tokens: 6 x about 400 tokens = about 2,400 tokens a minute.
3. Check the requests too: one request a minute per 1,000 tokens, so 6 requests need at least 6,000.
4. Add room: desk-chat got 10,000 tokens a minute (10 requests).

If a deployment is throttled, Microsoft's advice starts with lowering max output tokens, or sending fewer requests at once.

Values as shown on the recording day; the form's types, defaults and totals can change.
