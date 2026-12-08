import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

nemotron = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key= os.getenv("OPENAI_API_KEY")
)

# First API call with reasoning
response = nemotron.chat.completions.create(
  model="nvidia/nemotron-3-ultra-550b-a55b:free",
  messages=[
          {
            "role": "user",
            "content": "How many r's are in the word 'strawberry'?"
          }
        ],
  extra_body={"reasoning": {"enabled": True}}
)

# Extract the assistant message with reasoning_details
response = response.choices[0].message
print(response.content)

# Preserve the assistant message with reasoning_details
messages = [
  {"role": "user", "content": "How many r's are in the word 'strawberry'?"},
  {
    "role": "assistant",
    "content": response.content,
    "reasoning_details": response.reasoning_details  # Pass back unmodified
  },
  {"role": "user", "content": "Are you sure? Think carefully."}
]

# Second API call - model continues reasoning from where it left off
response2 = nemotron.chat.completions.create(
  model="nvidia/nemotron-3-ultra-550b-a55b:free",
  messages=messages,
  extra_body={"reasoning": {"enabled": True}}
)

response2 = response2.choices[0].message
print(response2.content)