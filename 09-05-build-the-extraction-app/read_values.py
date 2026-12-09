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

THRESHOLD = 0.80            # the desk's line: under it, a person checks
with open("media/open-reports.csv", encoding="utf-8") as file:
    known_tags = {row["tag"] for row in csv.DictReader(file)}  # each report's tag

for name, field in result.contents[0].fields.items():
    score = field.confidence or 0   # a value with no score counts as 0
    check = "" if score >= THRESHOLD else "  <- a person checks"
    if name == "tagNumber" and field.value not in known_tags:
        check = "  <- no such tag: a person checks"  # sure is not the same as right
    print(f"{name:<15}{str(field.value)[:19]:<20}{score:.2f}{check}")
