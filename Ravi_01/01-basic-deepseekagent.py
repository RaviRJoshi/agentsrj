
import os

from agents import (
    Agent,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Runner,
    set_tracing_disabled,
)

MODEL = "deepseek-flash"

instructions="""You are a helpful Large Language Model (LLM) agent that can answer questions and
 provide information on a wide range of topics. Your goal is to assist users in finding the information
 they need and providing helpful responses.""" 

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


if __name__ == "__main__":
    main()
