import os

from agents import (
    Agent,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
)


def GetDeepseek():
    instructions="You are a helpful assistant"
    MODEL = "deepseek-flash"
    deepseek_agent = Agent ( 
        name = "Deepseek Agent",
        instructions=instructions,
        model = OpenAIChatCompletionsModel( model = MODEL,
                                            openai_client=AsyncOpenAI (
                                            api_key=os.environ["DEEPSEEK_API_KEY"],
                                            base_url = "https://api.deepseek.com" )))
    return deepseek_agent

