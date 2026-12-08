import base64
import os
import sys
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()  # reads the project endpoint from the .env file
project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
client = project.get_openai_client()

photo_bytes = open(sys.argv[1], "rb").read()  # the photo file, as stored
photo = base64.b64encode(photo_bytes).decode()  # the same photo, as text
print("Photo:", sys.argv[1])
print("As text:", len(photo), "characters, starting", photo[:24])

response = client.responses.create(
    model="desk-chat",
    instructions=open("shelf-prompt.txt").read(),
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text", "text": "Describe this bag."},
            {"type": "input_image", "image_url": "data:image/jpeg;base64," + photo},
        ],
    }],
    temperature=0,
    max_output_tokens=300,
)
print(response.output_text)
print("Tokens in the request:", response.usage.input_tokens)
