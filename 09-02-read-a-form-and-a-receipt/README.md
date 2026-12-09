# Lesson 09-02: Read a form and a receipt with Azure Content Understanding

This folder contains the two sample document photos and the complete follow-along guide for Lesson 09-02 of **Microsoft AI-901: Azure AI Fundamentals**. Every personal detail on Sam's form and receipt is made up for this course.

## Files in this kit

- [`bag-report-form-sam.jpg`](bag-report-form-sam.jpg) — Photo of Sam Whitaker's Juniper Air delayed bag report form (`R-1001`, flight `JA 417`, bag tag `JA 4829`), uploaded to the **Document fields** prebuilt analyzer in Step 5.
- [`receipt-sam.jpg`](receipt-sam.jpg) — Photo of Sam's receipt from Harbor Outfitters (`64.20 USD`), uploaded to the **Receipt** prebuilt analyzer in Step 7.

---

## Follow-along steps (Steps 1–7)

Sign in to Microsoft Foundry (`https://ai.azure.com`) and open your **`juniper-desk`** project before starting Step 1.

1. **Step 1 — Deploy `gpt-4.1` as `desk-fields` (Custom settings):**
   Open **Catalog > Models** from the left sidebar, search for **`gpt-4.1`**, open the exact **`gpt-4.1`** model card, and select **Deploy > Custom settings**. Replace the proposed deployment name with **`desk-fields`**, confirm **Deployment type** is **Global Standard**, set **Tokens per Minute Rate Limit** to **`100000`** (100K TPM), and select **Deploy**.
2. **Step 2 — Deploy `gpt-4.1-mini` as `desk-fields-mini`:**
   Return to **Catalog > Models**, search for **`gpt-4.1-mini`**, open its card, select **Deploy > Custom settings**, name it **`desk-fields-mini`**, keep **Global Standard** at **`100000`** TPM, and select **Deploy**.
3. **Step 3 — Deploy `text-embedding-3-large` as `desk-embed`:**
   Return to **Catalog > Models**, search for **`text-embedding-3-large`**, open its card, select **Deploy > Custom settings**, name it **`desk-embed`**, keep **Global Standard** at **`100000`** TPM, and select **Deploy**.
   *(Deployments cost nothing while idle; you pay only for tokens and pages processed. On the filming day in Sweden Central: `gpt-4.1` ~$2/$8 per 1M input/output tokens, `gpt-4.1-mini` ~$0.40/$1.60 per 1M, `text-embedding-3-large` ~$0.13 per 1M, Document field extraction ~$0.02 per page.)*
4. **Step 4 — Services › Document Intelligence › Set model defaults:**
   Open **Models** in the sidebar to verify all three deployments show **Succeeded** (leave each row closed to stay clear of the keys panel). Then go to **Build > Services > Document Intelligence and Content Understanding**, open **General document extraction > Document fields**, and click **Set model defaults** on the orange banner. Choose:
   - Completion model alias: **`desk-fields`**
   - Completion model alias (mini): **`desk-fields-mini`**
   - Embedding model alias: **`desk-embed`**
   Click **Save defaults**. The orange **Model setup needed** banner disappears and **Run** becomes active. This setup is done once per Foundry resource.
5. **Step 5 — Document fields › upload Sam's report form:**
   Inside **General document extraction > Document fields**, click **Browse for files** and upload [`bag-report-form-sam.jpg`](bag-report-form-sam.jpg). Inspect the printed boxes (`Report number R-1001`, `Flight JA 417`, `Bag tag number JA 4829`) before pressing Run.
6. **Step 6 — Run analysis › Fields:**
   Click **Run** (analysis takes about 15 seconds) and inspect the **Fields** tab. Every box returns as a named field with a confidence percentage (`ReportNumber`, `ReportDate`, `FlightNumber`, `PassengerName`, `BagTagNumber`, and more). Click `ReportNumber`, `FlightNumber`, and `BagTagNumber` in the Fields list to watch each key-value pair light up directly on the form photo.
7. **Step 7 — Receipt › upload Sam's receipt › Run analysis:**
   Click **Back** to return to the prebuilt analyzers list, expand **Procurement**, open **Receipt [composed]**, click **Browse for files**, upload [`receipt-sam.jpg`](receipt-sam.jpg), and click **Run** (~13 seconds). Inspect the **Fields** tab, noting `MerchantName`, `MerchantPhoneNumber` (accurate digits flagged in red at low confidence), `TotalAmount`, and `TransactionDate`. Toggle **Hide missing fields** off and scroll to `TipAmount` (`Not found` at high confidence).

---

## Reference results: value against score

Every extracted value below matched the printed paper while confidence scores ranged from `0.36` to `0.94`:

| Field & extracted value | On the paper | Confidence score |
|---|---|---|
| `ReportNumber` — `R-1001` | matches | `0.82` (`81.60%`) |
| `FlightNumber` — `JA 417` | matches | `0.72` (`71.90%`) |
| `BagTagNumber` — `JA 4829` | matches | `0.76` (`75.70%`) |
| `TotalAmount` — `64.20 USD` | matches | `0.84` (`83.90%`) |
| `MerchantName` — `HARBOR OUTFITTERS` | matches | `0.76` (`75.60%`) |
| `MerchantPhoneNumber` — `(555) 010-2290` | matches | `0.36` (`36.00%`) |
| `TipAmount` — *(empty / Not found)* | empty, none on receipt | `0.94` (`93.70%`) |

> **Remember:** The score tells you **how sure** the analyzer is; checking the paper tells you **how right** it is.

---

## If a step fails (troubleshooting)

| Symptom / message | What went wrong | How to fix it |
|---|---|---|
| **Deploy fails with a quota message** | A brand-new free account may carry zero quota for `gpt-4.1`, `gpt-4.1-mini`, or `text-embedding-3-large`. | Upgrade your subscription to **pay-as-you-go** (this keeps your free credit while unlocking standard quota). |
| **`Model setup needed` banner returns later** | Model defaults belong to a single Foundry resource. | Check the top bar to confirm you are still inside your **`juniper-desk`** project. |
| **`Run` stays disabled (`Select required models to enable analysis.`)** | One or more default model slots were not saved. | Open **Model defaults** and verify all three slots (`desk-fields`, `desk-fields-mini`, `desk-embed`) are selected and saved. |

---

## Key terms

- **Azure Content Understanding** — Azure service that turns documents, images, audio, and video into structured fields.
- **Analyzer** — A reader configured for one kind of content, defining what to look for and which fields to return.
- **Prebuilt analyzer** — A ready-made Microsoft analyzer with a built-in schema for common documents such as receipts, invoices, and general forms.

---

## Decision practice question (AI-901)

**Scenario:** The courier that delivers found bags sends Juniper Air an invoice for every delivery. The desk wants the courier's name, the invoice number, and the amount due from each invoice starting today, without writing a schema of its own.

**Question:** Which option should the desk use?

- **A.** The Read analyzer
- **B.** The prebuilt Invoice analyzer
- **C.** The prebuilt Receipt analyzer
- **D.** `desk-chat` in its playground

### Answer: **B**

- **Why B is right:** Microsoft's built-in **Invoice** schema already defines vendor name, invoice number, and amount due out of the box.
- **Why A is wrong:** **Read** returns every word and its bounding box, but nothing labels which number is the invoice number or amount due.
- **Why C is wrong:** The **Receipt** schema is designed for retail receipts (merchant, date, total, tip) and omits invoice number and amount due.
- **Why D is wrong:** A chat model's wording can shift between runs and provides no per-field confidence scores, so downstream code cannot reliably act on it.

**Rule to keep:** If a prebuilt analyzer knows the paper, start there, because its schema is already written. Define your own fields only when no prebuilt analyzer matches your document.
