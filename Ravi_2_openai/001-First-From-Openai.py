from openai import OpenAI
from dotenv import load_dotenv
import json

MODEL="gpt-5.5"

load_dotenv(override=True)
client = OpenAI()


import json
from openai import OpenAI

client = OpenAI()

# ---------------------------------
# STEP 1: Define Python tools
# ---------------------------------

def add_numbers(a: int, b: int) -> int:
    return a + b


def multiply_numbers(a: int, b: int) -> int:
    return a * b


# ---------------------------------
# STEP 2: Define tools for the LLM
# ---------------------------------

add_numbers_json =   {
        "type": "function",
        "name": "add_numbers",
        "description": "Add two numbers and return the sum.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"}
            },
            "required": ["a", "b"],
            "additionalProperties": False
        },
        "strict": True
    }

multiply_numbers_json = {
        "type": "function",
        "name": "multiply_numbers",
        "description": "Multiply two numbers and return the product.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"}
            },
            "required": ["a", "b"],
            "additionalProperties": False
        },
        "strict": True
    }



TOOLS = [add_numbers_json, multiply_numbers_json] 


# ---------------------------------
# STEP 3: Tool mapping
# ---------------------------------

available_functions = {
    "add_numbers": add_numbers,
    "multiply_numbers": multiply_numbers
}

MODEL = "gpt-5.4"
SYSTEM_PROMPT = f"""
You are a helpful assistant that can perform mathematical operations using the following tools:
1. add_numbers(a: int, b: int) -> int: Adds two numbers and returns the sum.
2. multiply_numbers(a: int, b: int) -> int: Multiplies two numbers and returns the product.
"""


# ---------------------------------
# STEP 4: Agent orchestration
# ---------------------------------

def chat(user_message):

    print("\nUSER:", user_message)

    input_list = [
        {"role": "user", "content": user_message}
    ]

    MAX_ITERATIONS = 10

    for iteration in range(MAX_ITERATIONS):

        print(f"\nIteration: {iteration + 1}")

        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            tools=TOOLS,
            input=input_list
        )

        # Preserve model response
        input_list += response.output

        # Identify tool calls
        tool_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        # No tool calls: final answer
        if not tool_calls:
            print("\nASSISTANT:", response.output_text)
            return response.output_text

        # Execute requested tools
        for tool_call in tool_calls:

            function_name = tool_call.name
            arguments = json.loads(tool_call.arguments)

            print("\nTool requested:", function_name)
            print("Arguments:", arguments)

            function_result = available_functions[function_name](
                **arguments
            )

            print("Tool result:", function_result)

            # Send result back to LLM
            input_list.append({
                "type": "function_call_output",
                "call_id": tool_call.call_id,
                "output": str(function_result)
            })

    # Reached maximum iterations without final answer
    print("\nMaximum iterations reached. No final answer generated.")
    return None

# ---------------------------------
# STEP 5: Test the agent
# ---------------------------------
if __name__ == "__main__":
    cases = [
        ("Add 20 and 30, then multiply the result by 5.", "Expected: 250"),
    ]

    for case, expected in cases:
        chat(case)
