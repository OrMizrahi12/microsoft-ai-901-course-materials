# desk_request.py: send Sam's question to desk-chat and print the answer.
# It uses only libraries that come with Python: nothing to install.
import json
import textwrap
import urllib.request
from getpass import getpass

ENDPOINT = "<paste your Azure OpenAI endpoint here>"
ADDRESS = ENDPOINT + "/responses"
key = getpass("Paste your API key (it stays hidden): ")
request_text = open("sam_request.json").read()

request = urllib.request.Request(ADDRESS, data=request_text.encode(), method="POST")
request.add_header("api-key", key)
request.add_header("Content-Type", "application/json")
reply = urllib.request.urlopen(request)
answer = json.loads(reply.read())
print("Sent to:", ADDRESS)
print("Status:", reply.status)
print("Answer:")
print(textwrap.fill(answer["output"][0]["content"][0]["text"], 72))
