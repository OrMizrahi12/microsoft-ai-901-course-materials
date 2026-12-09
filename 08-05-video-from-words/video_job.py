import os
import time
import requests
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential

load_dotenv()  # reads the video endpoint from the .env file
scope = "https://cognitiveservices.azure.com/.default"
sign_in = DefaultAzureCredential().get_token(scope)  # the pass from az login
headers = {"Authorization": "Bearer " + sign_in.token}

request = {
    "model": "desk-video",
    "prompt": "A silver suitcase rides slowly around an empty airport baggage "
              "carousel at night. Soft light, no people.",
    "duration": 6,
    "resolution": "720p",
    "aspect_ratio": "16:9",
}
sent = time.time()
reply = requests.post(os.environ["VIDEO_ENDPOINT"], headers=headers, json=request)
job = reply.json()
print(f"Reply after {time.time() - sent:.1f} seconds")
print("Status:", job["status"])
print("Video in this reply:", "video" in job)
print("Job id starts:", job["request_id"][:8])

status = job["status"]
while status in ("IN_QUEUE", "IN_PROGRESS"):  # not finished yet: ask again
    time.sleep(10)
    status = requests.get(job["status_url"], headers=headers).json()["status"]
    print(f"{time.time() - sent:4.0f} s  {status}")

if status == "COMPLETED":
    video = requests.get(job["response_url"], headers=headers).json()["video"]
    file = requests.get(video["url"], headers=headers).content
    open("carousel-generated.mp4", "wb").write(file)
    print("Saved carousel-generated.mp4:", video["width"], "x", video["height"])
else:
    print("The job ended with status", status)
