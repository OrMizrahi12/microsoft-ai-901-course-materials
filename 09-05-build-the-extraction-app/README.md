# 09-05 Build the extraction app

On the reader page, a person picks an analyzer, uploads a photo, and checks every value and score by eye. In this lesson you build `read_values.py` in four small steps: start an asynchronous analysis from Python and wait while the library polls the job, print every returned value with its confidence score, flag any score under Juniper Air's `0.80` confidence threshold for human review, and add a local lookup against `media/open-reports.csv` so a confident wrong tag number (`JA 4329` at `0.90`) is caught before anyone acts on it.

## Files in this kit

| File | Purpose |
| --- | --- |
| `read_values.py` | Complete 35-line extraction app (`python read_values.py <file> <analyzer>`) |
| `paste/1-start-and-wait.py` | Part 1 (lines 1–24): client setup, `begin_analyze_binary`, `poller.done()`, and `poller.result()` |
| `paste/2-values.py` | Part 2 (lines 25–28): loop over `result.contents[0].fields.items()` and print name, value, and score |
| `paste/3-the-line.py` | Part 3 (lines 26–30): `THRESHOLD = 0.80` routing scores below `0.80` to `<- a person checks` |
| `paste/4-the-check.py` | Part 4 (lines 26–35): local `csv.DictReader` check against `media/open-reports.csv` for `tagNumber` |
| `schemas/receipt-schema.json` | 4-field custom analyzer schema for Juniper Air receipts (`merchant`, `date`, `total`, `essentialsOnly`) |
| `media/receipt-sam.jpg` | Sam Whitaker's essentials receipt (`HARBOR OUTFITTERS`, `$64.20`) |
| `media/tag-worn.jpg` | Worn warehouse bag tag (`WHITAKER / SAM`, rubbed `8` that reads as `JA 4329` at `0.90`) |
| `media/tag-clear.jpg` | Sam Whitaker's clear bag tag (`JA 4829`) |
| `media/open-reports.csv` | Juniper Air's open baggage reports (includes Sam's report `R-1001` for `JA 4829`) |
| `requirements.txt` | Python packages used by the app |
| `.env.example` | Environment variable template (`RESOURCE_ENDPOINT`) |

## Prerequisites

- Your `juniper-desk` folder with `.venv` active (`pip install -r requirements.txt`) and `.env` containing `RESOURCE_ENDPOINT`
- Azure CLI signed in (`az login`) with access to your Foundry / Azure AI Services resource
- `make_analyzer.py` and the `juniper_tag` custom analyzer from the previous schema lesson (plus `gpt-4.1` configured in Content Understanding model defaults)

## Follow-along steps

1. **Kit: `receipt-sam.jpg` into `media`** — copy `media/receipt-sam.jpg` into `~/juniper-desk/media/` (alongside `tag-clear.jpg`, `tag-worn.jpg`, and `open-reports.csv`), then open `media/receipt-sam.jpg` in VS Code to inspect the shop name, items, and total (`$64.20`).
2. **`schemas/receipt-schema.json`** — create `schemas/receipt-schema.json`, paste the schema from this kit, and save. It keeps `prebuilt-document` and `gpt-4.1`, extracts `merchant`, `date`, and `total`, and generates `essentialsOnly` (`boolean`) from the items.
3. **`python make_analyzer.py juniper_receipt schemas/receipt-schema.json`** — run this in the terminal to register the custom receipt analyzer:
   ```bash
   python make_analyzer.py juniper_receipt schemas/receipt-schema.json
   ```
   Wait for `Ready: juniper_receipt` and `Fields: merchant, date, total, essentialsOnly`.
4. **`read_values.py`, part 1** — create `read_values.py` in `~/juniper-desk/`, paste `paste/1-start-and-wait.py`, and save. It creates `ContentUnderstandingClient` with `DefaultAzureCredential()`, sends the file bytes via `begin_analyze_binary`, prints `poller.done()`, and waits on `poller.result()`.
5. **`python read_values.py media/receipt-sam.jpg juniper_receipt`** — run Part 1 in the terminal:
   ```bash
   python read_values.py media/receipt-sam.jpg juniper_receipt
   ```
   Watch `Finished yet? False` print immediately, followed several seconds later by `Finished after N seconds` once the library's polling loop finishes.
6. **Part 2 at the end, then the same command** — paste `paste/2-values.py` at the bottom of `read_values.py`, save, and re-run:
   ```bash
   python read_values.py media/receipt-sam.jpg juniper_receipt
   ```
   Confirm all four fields print with their confidence scores (`merchant`, `date`, `total`, and `essentialsOnly`).
7. **Part 3 over the bottom, then the same command** — select lines 26 to the end of `read_values.py`, paste `paste/3-the-line.py` over them, save, and re-run:
   ```bash
   python read_values.py media/receipt-sam.jpg juniper_receipt
   ```
   Confirm any value below `0.80` (such as `essentialsOnly`) is marked `<- a person checks`, while high-confidence fields stay clean.
8. **`python read_values.py media/tag-worn.jpg juniper_tag`** — open `media/tag-worn.jpg` in VS Code, type the command in the terminal, predict whether `tagNumber` will be flagged by the `0.80` line alone, then press Enter:
   ```bash
   python read_values.py media/tag-worn.jpg juniper_tag
   ```
   Notice that `JA 4329` scores around `0.90` and passes with no mark, showing that a confidence threshold alone cannot catch a confident misread.
9. **Part 4 over the bottom** — select lines 26 to the end of `read_values.py`, paste `paste/4-the-check.py` over them, save, and re-run the worn tag command:
   ```bash
   python read_values.py media/tag-worn.jpg juniper_tag
   ```
   Confirm `tagNumber` now prints `<- no such tag: a person checks` because `JA 4329` is not in `media/open-reports.csv`.
10. **The same command with `tag-clear.jpg`** — swap `worn` for `clear` and run again:
    ```bash
    python read_values.py media/tag-clear.jpg juniper_tag
    ```
    Confirm `JA 4829` passes with no mark because it matches Sam Whitaker's open report `R-1001` in `media/open-reports.csv`.

## Troubleshooting

- **Sign-in / authentication error** — run `az login` in the terminal and confirm your account has access to the resource named in `RESOURCE_ENDPOINT`.
- **Analyzer not found (`404`)** — check that your analyzer name uses an underscore (`juniper_receipt` or `juniper_tag`) and matches the exact name you created with `make_analyzer.py`.
- **`FileNotFoundError` / no such file** — make sure your terminal is inside the `juniper-desk` folder and that the photo and `open-reports.csv` are inside `media/`.
