# Lesson 08-05: Video from words, and why you wait

This folder contains the complete Python video-generation script, the one-page job walk-through, the environment template, and the package list for Lesson 08-05 of **Microsoft AI-901: Azure AI Fundamentals**.

> **Sign-in & cost note:** `video_job.py` reuses your existing Azure CLI sign-in from Lesson 04-06 (`az login`) through `DefaultAzureCredential` and reads only `VIDEO_ENDPOINT` from `.env`. Deploying the video model costs **$0 while idle**; each generated clip costs money (~$0.09/generated second at 720p, or about **$0.54** for a 6-second clip; ~$0.13/sec at 1080p, read December 2026). Watching the lesson is completely enough if you prefer not to incur clip charges. Keep `.env` private and never share it.

## Files in this kit

- [`video_job.py`](video_job.py) — the complete 40-line Python script filmed in the lesson (signs in with Entra ID, sends a 6-second 720p video request to `desk-video`, prints the fast `IN_QUEUE` job reply, polls every 10 seconds until `COMPLETED`, and saves `carousel-generated.mp4`).
- [`job-walkthrough.md`](job-walkthrough.md) — one-page reference walking through the four job states (`IN_QUEUE`, `IN_PROGRESS`, `COMPLETED`, `FAILED`), the reply URLs by role, and the AI-901 Sora 2 3-step exam pattern.
- [`.env.example`](.env.example) — template showing the single environment variable this lesson adds (`VIDEO_ENDPOINT`).
- [`requirements.txt`](requirements.txt) — the three Python libraries (`python-dotenv`, `azure-identity`, `requests`, all already in `.venv` since Module 4).

---

## Follow-along steps (Steps 1–6)

Run commands inside your `juniper-desk` folder with `(.venv)` active and your Azure CLI session signed in (`az login`).

1. **Step 1 — Compare with a fast synchronous reply:**
   ```bash
   python ask_desk_signed_in.py
   ```
   At the `Traveler:` prompt, type `Where is my bag?` and press Enter. Notice `desk-chat` returns its entire answer inside one reply in just a few seconds.

2. **Step 2 (optional; clip generation costs money) — Deploy a video model in Foundry:**
   In Microsoft Foundry, open your `juniper-desk` project, go to **Models + endpoints**, deploy a video model (in this lesson: `Fal-LTX-2.5-Fast` preview), and name the deployment `desk-video`.

3. **Step 3 — Add `VIDEO_ENDPOINT` to `.env`:**
   Copy the deployment's target endpoint URL from Foundry and append one line to `juniper-desk/.env` (see [`.env.example`](.env.example), no trailing spaces):
   ```text
   VIDEO_ENDPOINT=<your deployment endpoint URL>
   ```

4. **Step 4 — Create `video_job.py`:**
   Create a new file named `video_job.py` in `juniper-desk/`, paste all 40 lines from [`video_job.py`](video_job.py), and save. (We paste the entire program before running it so the polling loop is ready the moment Azure starts the job.)

5. **Step 5 — Run `video_job.py` and watch the job lifecycle:**
   ```bash
   python video_job.py
   ```
   Expect a fast initial reply (~2–4 seconds) with `Status: IN_QUEUE` and `Video in this reply: False`, followed by status lines every ~10 seconds until `COMPLETED` (typically 1–5 minutes depending on service load) and `Saved carousel-generated.mp4: 1280 x 720`.

6. **Step 6 — Open `carousel-generated.mp4`:**
   Open the saved MP4 in your local video viewer or browser. Notice the clip is generated from one sentence (never a camera recording), includes generated ambient audio, and carries built-in Content Credentials.

**Clean up when finished:** If you deployed `desk-video`, you can delete the deployment in Foundry once you finish (idle deployments cost $0, and deleting keeps your project tidy).

---

## Expected output (example run — timings vary)

```text
Reply after 2.6 seconds
Status: IN_QUEUE
Video in this reply: False
Job id starts: a5177b05
  15 s  IN_PROGRESS
  27 s  IN_PROGRESS
...
 138 s  COMPLETED
Saved carousel-generated.mp4: 1280 x 720
```

---

## When a step fails (troubleshooting)

| Error message / symptom | What went wrong | How to fix it |
|---|---|---|
| `KeyError: 'VIDEO_ENDPOINT'` | Step 3 was skipped or `.env` is missing `VIDEO_ENDPOINT`. | Add `VIDEO_ENDPOINT=...` to `juniper-desk/.env` with no spaces around `=` and save. |
| `KeyError: 'status'` right after running | The initial HTTP request was refused before returning a job JSON. | Temporarily print `reply.status_code` and `reply.text` once: **401/403** → run `az login` again or verify your Foundry User / Azure AI User role (Lesson 04-06); **404** → check `VIDEO_ENDPOINT` and deployment name `desk-video`; **400** mentioning duration/resolution → check supported values for your chosen video model. |
| `The job ended with status FAILED` | The prompt was refused by safety filters or the backend failed to render. | Adjust the prompt wording and try again (note that failed jobs may still incur usage charges depending on provider terms). |

---

## Decision practice question (AI-901)

**Scenario:** Rosa wants a second clip for another display. The first reply comes back in seconds and says `IN_QUEUE`. A teammate sees no video, calls it a failure, and tells Alex to send the request again.

**Question:** What should Alex's app do next?

- **A.** Send the request again until a reply holds the video.
- **B.** Wait five minutes, then fetch the file.
- **C.** Ask for the status every few seconds, and fetch the file when it says `COMPLETED`.
- **D.** Fetch the file at once from the addresses in the first reply.

### Answer: **C**

- **Why C is right:** Polling the status endpoint is the only reliable way for the app to know when the finished clip is ready, fetching `carousel-generated.mp4` once `COMPLETED` arrives.
- **Why A is wrong:** The first reply was never going to carry the video. Every retry launches another asynchronous job and adds another ~$0.54 charge to Juniper Air's bill.
- **Why B is wrong:** A fixed five-minute timer is only a guess. Video jobs can finish in one minute or take five, so a fixed wait either wastes minutes unnecessarily or tries to download before the file is ready.
- **Why D is wrong:** The video file does not exist yet when that first `IN_QUEUE` reply arrives.
