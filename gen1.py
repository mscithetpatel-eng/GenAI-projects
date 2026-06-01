from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


client = OpenAI(
    api_key = os.getenv("OPENAI_API_KEY")
)

response = client.responses.create(
    model="gpt-3.5-turbo",
    instructions="act as my helpful assistant",
    input="Explain me functions with examples"
)

print(response.output_text)