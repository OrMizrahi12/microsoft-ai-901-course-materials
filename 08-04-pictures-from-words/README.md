# Lesson 08-04: Pictures from words: image generation

This folder contains the finished 22-line Python script, the eight lines written for Tom from Sam's photo, extra traveler descriptions to try, the package list, and the environment template for Lesson 08-04 of **Microsoft AI-901: Azure AI Fundamentals**.

> **Sign-in note:** `draw_bag.py` reuses your existing Azure CLI sign-in (`az login`) through `DefaultAzureCredential` and reads your Azure AI resource address (`RESOURCE_ENDPOINT`) from `.env` (set in Lesson 06-04). It reads **no API key**. Keep your `.env` file private and never share it or open it on screen.

## Files in this kit

- [`draw_bag.py`](draw_bag.py) — the 22-line Python script that reads `sam-bag-for-tom.txt`, sends an image generation request to your `desk-image` deployment (`size="1024x1024"`, `quality="medium"`), decodes the Base64 response, and saves `drawn-bag.png`.
- [`sam-bag-for-tom.txt`](sam-bag-for-tom.txt) — the eight plain lines describing Sam's suitcase (pasted into the image playground in Step 04 and read from disk on line 13 of `draw_bag.py`).
- [`descriptions-to-draw.txt`](descriptions-to-draw.txt) — sample traveler descriptions (Sam, Camille, Dale, Hannah) with an experiment to try. Every traveler and bag is made up for this course.
- [`requirements.txt`](requirements.txt) — the Python packages used by the script (`azure-ai-projects`, `azure-identity`, `openai`, `python-dotenv`, already installed in `.venv`).
- [`.env.example`](.env.example) — template showing the environment variable `draw_bag.py` reads (`RESOURCE_ENDPOINT`).

---

## Follow-along steps (Steps 01–06)

Run every command inside your `juniper-desk` folder with your Python virtual environment `(.venv)` active and your Azure CLI session signed in (`az login`).

1. **Step 01 / 06 — Filter the model catalog:** Open your `juniper-desk` project in Microsoft Foundry, go to **Catalog > Models**, expand **Inference tasks** on the left, and check **Text to image**. Open **gpt-image-1-mini** to inspect its Quick facts (Input type: `text, image`; Output type: `image`).
2. **Step 02 / 06 — Deploy with Custom settings:** Click **Deploy > Custom settings**, replace the proposed deployment name with `desk-image`, confirm **Deployment type** is **Global Standard** (billed per request, nothing while idle), check the **Requests per Minute Rate Limit** box and the quota total after the slash, and click **Deploy**.
3. **Step 03 / 06 — Inspect the image playground:** After deployment finishes, Foundry opens straight into `desk-image`'s **Image playground**. Confirm the prompt box at the bottom, **Size** at `1024x1024`, and **Quality** at `Medium`.
4. **Step 04 / 06 — Paste lines and generate:** Copy [`sam-bag-for-tom.txt`](sam-bag-for-tom.txt) into your `juniper-desk` folder, open it to review the eight lines, paste all eight lines into the playground prompt box, and click the generate button. Wait about 18 seconds for the drawing to appear. Notice that every line of the description is on the drawing, yet the drawing is not Sam's suitcase — and nothing on the playground page itself states it was generated with AI.
5. **Step 05 / 06 — Create `draw_bag.py`:** In Visual Studio Code inside `juniper-desk/`, create `draw_bag.py`, paste the 22 lines from [`draw_bag.py`](draw_bag.py), and save.
6. **Step 06 / 06 — Run `draw_bag.py`:**
   ```bash
   python draw_bag.py
   ```
   After a brief wait, confirm the terminal prints:
   ```text
   Saved drawn-bag.png
   ```
   Open `drawn-bag.png` and compare it beside your playground drawing: the exact same eight lines sent to the same deployment produce a different suitcase every time.

---

## Check Content Credentials & the desk's transparency rule

Although neither the playground nor a desktop image viewer shows an on-screen badge, Azure embeds **Content Credentials** inside the PNG file. You can inspect `drawn-bag.png` on the public Content Credentials verification page (`https://verify.contentauthenticity.org`), which reads:

- **Issued by:** `Microsoft Corporation`
- **Content summary:** `This image was generated with an AI tool.`
- **AI tool used:** `Azure OpenAI ImageGen`

Because re-saving an image into another format or taking a screenshot strips that hidden file label — and people look at pictures on their screens, not inside a file checker — Juniper Air's **Transparency** rule (Row 05 on the desk's rule sheet) adds one clear requirement for pictures:

> **Every generated drawing goes out visibly marked as an AI drawing from the traveler's words, travels beside those words, and never goes out as a photo of the bag.**

---

## Try it yourself

Open [`descriptions-to-draw.txt`](descriptions-to-draw.txt) and try Camille's three-word description (`A purple travel bag`) twice in the playground or through `draw_bag.py`. Then add one detail at a time (soft or hard shell, wheels or strap, handle colour) and see how many different bags still fit the exact same words.

---

## When a step fails (troubleshooting)

| Symptom / error | What went wrong | How to fix it |
|---|---|---|
| Quota shows `0` after the slash in Step 02 | New free accounts often start with zero quota for image models, so Azure refuses Deploy. | Pick another image model from the filtered Text to image list, upgrade to pay-as-you-go, or follow along with the lesson. |
| Request blocked with a filter notice | The Foundry content filter flagged something in the prompt wording. | Rewrite the description plainly and try again. |
| `DeploymentNotFound` error from `draw_bag.py` | The `model="desk-image"` value on line 15 does not match a live deployment name in your resource, or a brand-new deployment is still propagating. | Verify the deployment name in Foundry and wait 1–2 minutes after creating a new deployment before calling it from Python. |
| `KeyError: 'RESOURCE_ENDPOINT'` | `RESOURCE_ENDPOINT` is missing from `.env`. | Copy `.env.example` to `.env` and add your Azure AI resource endpoint from Foundry's Home page (Lesson 06-04), with a trailing slash. |
| `CredentialUnavailableError` or `401` / `403` | Your Azure CLI session expired or lacks access to the resource. | Run `az login` and confirm your account has the **Azure AI User** role on the resource. |

---

## Key terms

- **Image generation** — making a new picture from a description in words.
- **Diffusion** — cleaning random dots step by step toward what a prompt describes.
- **Quota** — the maximum capacity your subscription may use for one model in one region.

---

## Decision practice question (AI-901)

**Scenario:** Camille Laurent wrote only `"a purple travel bag"` with no photo, and the desk can draw a picture from her words.

**Question:** What should the desk do with that drawing?

- **A.** Give it to Tom as the photo of her bag, to match by eye.
- **B.** Give it to Tom beside her words, marked as an AI drawing, never as a photo.
- **C.** Send it unmarked, because the file already records that it was generated.
- **D.** Draw it again until it shows her own bag.

### Answer: **B**

- **Why B is right:** Under transparency, giving Tom the drawing beside Camille's words and visibly marking it as an AI drawing keeps everyone honest about what the picture is and what it cannot show.
- **Why A is wrong:** A drawing made from three words invents a brand-new bag, so Tom would hunt for the drawn bag and walk past Camille's luggage.
- **Why C is wrong:** Content Credentials sit hidden inside the file where nobody sees them on screen, and a re-saved copy or screenshot strips them away.
- **Why D is wrong:** The image model never saw Camille's bag; every retry starts over from fresh random dots and invents another purple bag.
