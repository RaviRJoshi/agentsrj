# Using DeepSeek an an alternate to OpenAI Models

import os

from agents import (
    Agent,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Runner,
    set_tracing_disabled,
)

MODEL = "deepseek-flash"

instructions = "You are a helpful assistant with an uncanny ability to tell jokes"

# Create DeepSeek client
deepseek_client = AsyncOpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com"
)

# Disable OpenAI tracing (optional, but useful when using another provider)
set_tracing_disabled(disabled=True)

# Configure model
deepseek_model = OpenAIChatCompletionsModel(
    model=MODEL,
    openai_client=deepseek_client
)

agent = Agent(
    name="Haiku Agent",
    instructions=instructions,
    model=deepseek_model,
    tools=TOOLS
)

if __name__ == "__main__":
    result = Runner.run_sync(
        agent,
        "Tell me a joke about C Programmers"
    )
    print(result.final_output)



# import os
# from openai import OpenAI

# client = OpenAI(
#     api_key=os.environ["DEEPSEEK_API_KEY"],
#     base_url="https://api.deepseek.com"
# )

# response = client.responses.create(
#     model="deepseek-flash",
#     instructions="You are a helpful assistant with an uncanny ability to tell jokes.",
#     input="Tell me a joke about C programmers."
# )

# print(response.output_text)
