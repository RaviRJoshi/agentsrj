import os

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
)

DEEPSEEK_MODEL = "deepseek-flash"


def GetDeepseek(model=DEEPSEEK_MODEL):
    # Create DeepSeek client
    deepseek_client = AsyncOpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com"
    )
    # Configure model
    deepseek_model = OpenAIChatCompletionsModel(
        model=model,
        openai_client=deepseek_client
    )

    return deepseek_model


if __name__ == "__main__":
    deepseek_model = GetDeepseek()

