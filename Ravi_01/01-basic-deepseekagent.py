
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
)

instructions="You are a helpful assistant"
MODEL = "deepseek-v4-pro"
deepseek_agent = Agent ( name = "Deepseek Agent",
                 instructions=instructions,
                 model = OpenAIChatCompletionsModel( model = MODEL,
                                                     openai_client=AsyncOpenAI (
                                                     api_key=os.environ["DEEPSEEK_API_KEY"],
                                                     base_url = "https://api.deepseek.com" )))


if __name__ == "__main__":
    result = Runner.run_sync(
        deepseek_agent,
        "Tell me a joke about Rust Programmers"
    )
    print(result.final_output)
