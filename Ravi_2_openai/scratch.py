import os

from agents import Agent, Runner, function_tool
from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-5.4-mini"
load_dotenv(override=True)

@function_tool
def Add(a: int, b: int) -> int:
    print(f"\n[Add TOOL] Adding {a} and {b}")
    return a + b

@function_tool
def Multiply(a: int, b: int) -> int:
    print(f"\n[Multiply TOOL] Multiplying {a} and {b}")
    return a * b

TOOLS = [Add, Multiply]

instructions =  "You are a mathematician. You can perform addition and multiplication using the provided tools." \
                " Use you math ability to perform other calculations." \
                "Finally explain how you arrived at the final answer. " \
                "Use the tools to perform calculations."
agent = Agent(name = "General Agent",
              instructions = instructions,
              model = MODEL,
              tools = TOOLS)


if __name__ == "__main__":
    cases = [
        "Add 3 to 5 and then multiply the result by 2. Finally divide the final result by 4.",
    ]
    for case in cases:
        print(f"Case: {case}")
        print("_______________________________")
        result = Runner.run_sync(agent, case)
        print(f"Result: {result.final_output}" )