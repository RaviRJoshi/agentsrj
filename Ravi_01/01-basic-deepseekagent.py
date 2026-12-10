
import os

from agents import (
    Agent,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Runner,
    set_tracing_disabled,
)
from openai import OpenAI

# Disable OpenAI tracing (optional, but useful when using another provider)
set_tracing_disabled(disabled=True)



MODEL = "deepseek-flash"

# -------- Agent API Example
deepseek_async_client = AsyncOpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com"
)

# Configure model
deepseek_model = OpenAIChatCompletionsModel(
    model=MODEL,
    openai_client=deepseek_async_client
)

instructions="""You are a helpful Large Language Model (LLM) agent that can answer questions and
 provide information on a wide range of topics. Your goal is to assist users in finding the information
 they need and providing helpful responses.""" 

deepseek_agent = Agent(
    name="Haiku Agent",
    instructions=instructions,
    model=deepseek_model,
)



def main():
    history = []
    while True:
        question = input("Ask a question (or type 'exit' or 'quit'): ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue

        history.append({"role": "user", "content": question})
        result = Runner.run_sync(deepseek_agent, history)
        history = result.to_input_list()
        print(result.final_output)
# ------------ End of Agent API Example

def main2():
    deepseek_client = OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com"
    )

    history = []
    while True:
        question = input("Ask a question (or type 'exit' or 'quit'): ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue

        history.append({"role": "user", "content": question})
        response = deepseek_client.responses.create(
            model=MODEL,
            input=history
        )
        history.append({"role": "assistant", "content": response.output_text})
        print(response.output_text)

if __name__ == "__main__":
    main2()
