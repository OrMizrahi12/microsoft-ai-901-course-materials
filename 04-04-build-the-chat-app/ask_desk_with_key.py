import os
import textwrap
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads the endpoint and the key from the .env file
client = OpenAI(
    base_url=os.environ["FOUNDRY_ENDPOINT"],
    api_key=os.environ["FOUNDRY_KEY"],
)
print("Client ready for:", client.base_url)

system_prompt = open("system-prompt.txt").read()
question = input("Traveler: ")
response = client.responses.create(
    model="desk-chat",
    input=[{"role": "system", "content": system_prompt},
           {"role": "user", "content": question}],
    temperature=0,
    max_output_tokens=300,
)
print(textwrap.fill("Desk: " + response.output_text, 72))
