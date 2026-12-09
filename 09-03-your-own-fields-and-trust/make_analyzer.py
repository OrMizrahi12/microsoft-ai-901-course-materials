# make_analyzer.py - make an analyzer of your own from a schema file.
# Usage: python make_analyzer.py <name> <schema file>
import json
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

name, schema_file = sys.argv[1], sys.argv[2]
with open(schema_file, encoding="utf-8") as file:
    schema = json.load(file)

poller = client.begin_create_analyzer(name, resource=schema, allow_replace=True)
analyzer = poller.result()                 # making an analyzer takes a few seconds
print("Ready:", analyzer.analyzer_id)
print("Fields:", ", ".join(schema["fieldSchema"]["fields"]))
