# 09-03 Your own fields from a photo, and when to trust a value

Microsoft Foundry's ready-made readers cover forms and receipts, yet none of them knows an airline luggage tag. In this lesson you write a JSON schema listing the exact values Juniper Air's baggage desk needs, build a **custom analyzer** from that schema using the Azure Content Understanding SDK, add a classified field that judges the photo directly, set a **confidence threshold**, and see why a high score still needs a check against your own records.

## Files in this kit

| File | Purpose |
| --- | --- |
| `schemas/tag-schema-start.json` | Starter 4-field schema (`tagNumber`, `airline`, `flight`, `destination`) with `estimateFieldSourceAndConfidence: true` |
| `schemas/tag-condition-block.json` | The 5th field (`tagCondition`, `method: "classify"`, `enum: ["clear", "damaged"]`) added in Step 7 |
| `schemas/tag-schema.json` | Complete 5-field schema after adding `tagCondition` |
| `make_analyzer.py` | Registers or updates a custom analyzer from a schema file (`allow_replace=True`) |
| `try_tag.py` | Runs an analyzer on one tag photo and prints each returned value with its confidence score |
| `media/tag-clear.jpg` | Sam Whitaker's clear bag tag (`JA 4829`) |
| `media/tag-worn.jpg` | Worn warehouse tag (`WHITAKER / SAM`, rubbed `8` that reads as `JA 4329` at `0.90`) |
| `media/open-reports.csv` | Juniper Air's open baggage reports (includes Sam's report `R-1001` for `JA 4829`) |

## Prerequisites

- Your `juniper-desk` folder with `.venv` active and `.env` containing `RESOURCE_ENDPOINT`
- Azure CLI signed in (`az login`)
- Foundry Content Understanding model defaults configured with `gpt-4.1`

## Follow-along steps

1. **Copy the kit media into `media/`** — place `tag-clear.jpg`, `tag-worn.jpg`, and `open-reports.csv` inside `~/juniper-desk/media/`. Open `media/tag-clear.jpg` in VS Code to see the four values the desk needs (`JUNIPER AIR`, `HARBOR CITY`, `JA 417`, `JA 4829`).
2. **Create `schemas/tag-schema.json`** — copy the contents of `schemas/tag-schema-start.json` into `schemas/tag-schema.json` and save. Notice `baseAnalyzerId: "prebuilt-document"`, `models.completion: "gpt-4.1"`, `estimateFieldSourceAndConfidence: true`, and four `extract` fields (`tagNumber`, `airline`, `flight`, `destination`).
3. **Create `make_analyzer.py`** — copy `make_analyzer.py` into your project folder. It signs in with `DefaultAzureCredential()`, calls `begin_create_analyzer(..., allow_replace=True)`, and prints `Ready:` with the field list.
4. **Install the SDK** — with `.venv` active in the terminal, run:
   ```bash
   pip install azure-ai-contentunderstanding
   ```
5. **Register `juniper_tag`** — build the custom analyzer on Azure:
   ```bash
   python make_analyzer.py juniper_tag schemas/tag-schema.json
   ```
   Wait ~15 seconds for `Ready: juniper_tag` and `Fields: tagNumber, airline, flight, destination`.
6. **Create `try_tag.py` and run on `tag-clear.jpg`** — copy `try_tag.py` into your project folder, then run:
   ```bash
   python try_tag.py juniper_tag media/tag-clear.jpg
   ```
   Confirm all four extracted values match Sam's tag and arrive with confidence scores.
7. **Add `tagCondition` and update `juniper_tag`** — in `schemas/tag-schema.json`, add a comma after `destination`'s closing brace, paste `schemas/tag-condition-block.json` (`method: "classify"`, `enum: ["clear", "damaged"]`), save, and rerun:
   ```bash
   python make_analyzer.py juniper_tag schemas/tag-schema.json
   python try_tag.py juniper_tag media/tag-clear.jpg
   ```
   Confirm `Fields` lists five names and `tagCondition` returns `clear` with its own confidence score.
8. **Test the 0.80 threshold on `media/tag-worn.jpg`** — inspect `media/tag-worn.jpg` in VS Code (`WHITAKER / SAM`, rubbed `8`, torn lower edge), predict whether `tagNumber` will fall under `0.80`, then run:
   ```bash
   python try_tag.py juniper_tag media/tag-worn.jpg
   ```
   Run it a second time to confirm the confident misread (`JA 4329` at `0.90`, well above `0.80`, and `tagCondition` `None` at `0.84`).
9. **Verify against `media/open-reports.csv`** — open `media/open-reports.csv` in VS Code, press `Ctrl+F`, search for `JA 4329` (`No results` → send to a person), then search for `JA 4829` (`R-1001`, flight `417`, Sam's navy hard-shell suitcase with a yellow ribbon).

## Key terms

- **Custom analyzer** — An analyzer built from your own JSON schema defining the exact fields, types, descriptions, and methods (`extract`, `classify`, or `generate`) to return.
- **Confidence threshold** — A cutoff score defined in your own application logic below which an extracted or classified value is routed to a person instead of trusted automatically.

## Troubleshooting

- **`InvalidAnalyzerId`** — Content Understanding analyzer IDs allow only letters, digits, and underscores (no dashes). Use `juniper_tag`, not `juniper-tag`.
- **`InvalidFieldSchema` when `estimateFieldSourceAndConfidence` is `false`** — Fields using `"method": "extract"` require `"estimateFieldSourceAndConfidence": true` in `config`.
- **Authentication error** — Run `az login` in the terminal and confirm your account has access to the Foundry resource named in `RESOURCE_ENDPOINT`.
- **Model not found** — Confirm your Foundry project has a `gpt-4.1` deployment configured in Content Understanding model defaults (or update `models.completion` in `tag-schema.json` to match your deployment name).
