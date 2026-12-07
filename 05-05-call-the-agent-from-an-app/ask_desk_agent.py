import os
import textwrap
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()  # reads the project endpoint from the .env file
project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
    allow_preview=True,
)
client = project.get_openai_client(agent_name="baggage-desk-agent")

conversation = client.conversations.create()
print("Conversation:", conversation.id)

def ask(question):
    response = client.responses.create(conversation=conversation.id, input=question)
    print(textwrap.fill("Agent: " + response.output_text, 72))

ask(input("Sam: "))
ask(input("Sam: "))
