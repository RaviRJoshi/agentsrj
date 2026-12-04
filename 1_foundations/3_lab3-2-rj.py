from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()


messages = [
    {"role": "system", "content": "You are a helpful assistant"},
]




