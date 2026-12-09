# read_values.py - turn a paper into values, and send the unsure ones to a person.
# Usage: python read_values.py <file> <analyzer>
import csv
import os
import sys
import time

from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()
client = ContentUnderstandingClient(
    endpoint=os.environ["RESOURCE_ENDPOINT"],
    credential=DefaultAzureCredential(),
)

path, analyzer = sys.argv[1], sys.argv[2]
started = time.time()
with open(path, "rb") as file:
    poller = client.begin_analyze_binary(analyzer, binary_input=file.read())
print(f"{path}: analysis started. Finished yet? {poller.done()}")
result = poller.result()    # waits here: the library asks until it is done
print(f"Finished after {time.time() - started:.0f} seconds")
