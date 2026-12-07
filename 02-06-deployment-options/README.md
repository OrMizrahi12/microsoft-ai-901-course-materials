# 02-06 Deployment options: name, type, version and limits

When we made desk-chat we chose only its name and left every other setting on the form as it was. In this lesson you read what those settings decided, pick a deployment type by asking who waits for each answer, push a second deployment, desk-tiny, past its limit on purpose, and then set desk-chat's limit for the desk's busiest minute.

## What to remember
- **Deployment name:** the name you give your own deployment; the model keeps the name its maker gave it.
- **Model version:** the exact release of the model a deployment runs.
- **Deployment type:** where in the world a deployment handles its requests, and how.
- **Tokens per minute:** the tokens a deployment may handle in a minute, counting what goes in and what comes out.
- **Rate limit:** the most work a deployment accepts in a minute (tokens, and the requests they allow).
- **Throttling:** work past the limit is turned away, so the system stays stable.

## For the exam
Pick the type by whether someone waits for each answer: a Standard type when they do, Batch for a pile nobody waits for, Provisioned Throughput for a heavy, steady load with capacity reserved ahead. One model can have many deployments, each with its own name, type and limit.

## Files
- `deployment-options-card.md`: the four settings, all nine deployment types the form offered, the rule for the type, the limit and what happens past it, and how desk-chat's limit was worked out.

This lesson has nothing to install or run.
