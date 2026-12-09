# try_recording.py - read one recording, print each value and its score.
# Usage: python try_recording.py <analyzer name> <audio or video file>
import os
import sys

from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()
client = ContentUnderstandingClient(
    endpoint=os.environ["RESOURCE_ENDPOINT"],
    credential=DefaultAzureCredential(),
)

name, recording = sys.argv[1], sys.argv[2]
with open(recording, "rb") as file:
    poller = client.begin_analyze_binary(name, binary_input=file.read())
result = poller.result()              # takes about half a minute
for content in result.contents:
    for field_name, field in (content.fields or {}).items():
        value = "(empty)" if field.value in (None, "") else str(field.value)
        score = "no score" if field.confidence is None else f"{field.confidence:.2f}"
        print(f"{field_name:<15} {value:<34} {score}")
