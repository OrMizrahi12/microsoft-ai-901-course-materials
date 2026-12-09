# try_tag.py - read one photo with an analyzer, print each value with its score.
# Usage: python try_tag.py <name> <photo>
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

name, photo = sys.argv[1], sys.argv[2]
with open(photo, "rb") as file:
    poller = client.begin_analyze_binary(name, binary_input=file.read())
result = poller.result()                    # reading a photo takes about ten seconds
for field_name, field in result.contents[0].fields.items():
    score = "no score" if field.confidence is None else f"{field.confidence:.2f}"
    print(f"{field_name:<14} {str(field.value):<20} {score}")
