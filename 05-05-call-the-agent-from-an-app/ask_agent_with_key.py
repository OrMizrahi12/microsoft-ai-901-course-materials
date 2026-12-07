import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # the same .env: the key that desk-chat accepts
client = OpenAI(
    base_url=os.environ["PROJECT_ENDPOINT"] + "/openai/v1",
    api_key=os.environ["FOUNDRY_KEY"],
)
agent = {"name": "baggage-desk-agent", "type": "agent_reference"}
response = client.responses.create(
    input="What can I buy while my bag is missing?",
    extra_body={"agent_reference": agent},
)
print(response.output_text)
