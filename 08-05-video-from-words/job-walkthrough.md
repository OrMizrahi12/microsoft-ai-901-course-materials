# Job Walk-Through: One Video Request from Start to MP4

When your app asks a chat model a question, the full answer comes back inside one fast reply. Generating even six seconds of video requires cleaning up about 150 frames in sync, so the service runs the work in the background (**asynchronous**) and hands back a job ticket right away.

## The four stages of a video job (real run output)

### 1. Start the job (`POST` to `VIDEO_ENDPOINT`)
The first reply arrives in seconds — just as fast as a chat call — and holds **no video**:

```text
Reply after 2.6 seconds
Status: IN_QUEUE
Video in this reply: False
Job id starts: a5177b05
```

Inside the JSON reply, the service also gives your app three job links (your code keeps them in memory and never prints them, because they contain the full job identifier):
- `status_url` — the address your app polls to check whether the job is still waiting, running, or finished.
- `response_url` — the address your app calls **after** `COMPLETED` to get the finished video's metadata (`width`, `height`, and download `url`).
- `cancel_url` — an address that lets an app cancel a queued job if it is no longer needed.

### 2. Poll the status (`GET` `status_url` every 10 seconds)
Azure does not call your app back when the video finishes, so your loop asks on a steady timer (**polling**):

```text
  15 s  IN_PROGRESS
  27 s  IN_PROGRESS
  38 s  IN_PROGRESS
  57 s  IN_PROGRESS
  70 s  IN_PROGRESS
  84 s  IN_PROGRESS
  97 s  IN_PROGRESS
 110 s  IN_PROGRESS
 124 s  IN_PROGRESS
 138 s  COMPLETED
```

Run times vary with service load (typically 1 to 5 minutes). In this run, 10 checks ran across ~2.5 minutes total.

### 3. Fetch and save the finished file (`GET` `response_url`, then `video["url"]`)
Only once `status == "COMPLETED"` does the script fetch the video details, download the video bytes with the same Microsoft Entra ID pass, and write the file to disk:

```text
Saved carousel-generated.mp4: 1280 x 720
```

### 4. What a failed run looks like (`else` branch)
If a prompt is refused or the backend cannot finish the job, the status leaves `IN_QUEUE` / `IN_PROGRESS` with `FAILED` (or another non-completed status). The `else` branch catches it cleanly instead of crashing:

```text
The job ended with status FAILED
```

---

## The golden rule of asynchronous video jobs
> **Never send the initial request again just because the reply has no video.**
> Every new `POST` starts a brand-new asynchronous job and adds another clip charge to your bill (~$0.54 per 6-second 720p clip on `Fal-LTX-2.5-Fast`). Always poll the job you already started.

## AI-901 exam note (Sora 2 and the 3-step pattern)
Official AI-901 learning materials illustrate this exact same three-step asynchronous pattern using **Sora 2**:
1. **Start the job** (send the prompt, receive a job ID and initial status).
2. **Poll the status** (check periodically until the job completes).
3. **Download the video** (fetch the finished MP4 once ready).

Regardless of which video model is deployed in Foundry, the exam tests **why** video generation runs asynchronously (generating video requires substantial time and computing power) and **how** an app safely retrieves the result (polling status until `COMPLETED`).
