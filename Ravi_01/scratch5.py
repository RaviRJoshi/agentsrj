
from agents import (
    Runner,
)
from GetDeepseek import GetDeepseek

if __name__ == "__main__":
    agent = GetDeepseek()
    agent.name = "Deepseek Agent"
    agent.instructions = "You are a helpful assistant with an uncanny ability to tell jokes"
    result = Runner.run_sync(agent, "Tell me a joke about Rust Programmers")
    print(result.final_output)
    