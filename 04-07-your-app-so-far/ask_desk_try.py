import os
import textwrap
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()  # reads the project endpoint from the .env file
project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()
print("Client ready for:", client.base_url)

system_prompt = open("system-prompt.txt").read()
print("You are writing to Juniper Air's AI assistant.")
print("A person on the desk team decides every claim.")
question = input("Traveler: ")
response = client.responses.create(
    model="desk-chat",
    instructions=system_prompt,
    input=question,
    temperature=0,
    max_output_tokens=300,
)
print(textwrap.fill("Desk: " + response.output_text, 72))
