import json
import os
import sys
import textwrap
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.textanalytics import TextAnalyticsClient
from azure.ai.projects import AIProjectClient

load_dotenv()  # reads the two addresses from the .env file
credential = DefaultAzureCredential()  # the sign-in from az login
language_client = TextAnalyticsClient(
    endpoint=os.environ["RESOURCE_ENDPOINT"],
    credential=credential,
)
project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=credential,
)
model_client = project.get_openai_client()

text = open(sys.argv[1], encoding="utf-8").read()
result = language_client.detect_language([text])[0]
detected = result.primary_language
print("Language: ", detected.name)

private_kinds = ["Person", "Address", "PhoneNumber", "Email",
                 "USUKPassportNumber"]  # what the desk hides
details = language_client.recognize_pii_entities(
    [text],
    language=detected.iso6391_name,
    categories_filter=private_kinds,
)
hidden = details[0].redacted_text
print(textwrap.fill("Hidden:    " + hidden, 72))

response = model_client.responses.create(
    model="desk-chat",
    instructions=(
        "You triage messages for an airline baggage desk. "
        "Answer with JSON only: "
        '{"summary": "one English sentence, at most 15 words", '
        '"sentiment": "positive, neutral, negative or mixed"}'
    ),
    input=hidden,  # the model never sees the personal details
    temperature=0,
    max_output_tokens=300,
)
answer = json.loads(response.output_text)
print("Sentiment:", answer["sentiment"])
print(textwrap.fill("Summary:   " + answer["summary"], 72))
