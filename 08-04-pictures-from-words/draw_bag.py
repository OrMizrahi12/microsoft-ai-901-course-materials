import base64
import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

load_dotenv()  # reads the resource's address from the .env file
token = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
client = OpenAI(base_url=os.environ["RESOURCE_ENDPOINT"] + "openai/v1/", api_key=token)

description = open("sam-bag-for-tom.txt").read()  # the lines written for Tom
result = client.images.generate(
    model="desk-image",  # our deployment's name
    prompt=description,
    size="1024x1024",
    quality="medium",
)
picture = base64.b64decode(result.data[0].b64_json)  # from text back to a file
open("drawn-bag.png", "wb").write(picture)
print("Saved drawn-bag.png")
