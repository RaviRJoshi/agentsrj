# README Testing how parallel execution works

# %%
import json

from dotenv import load_dotenv
from openai import OpenAI

MODEL="gpt-5.6-luna"

system_prompt = """
You are an order processing assistant.

You have access to the following tools:

1. get_order_details_tool:
   Retrieves order details using an order ID.

2. calculate_discount_tool:

3. send_order_confirmation_tool:
   Sends an order confirmation for the given order ID and final amount.

4. record_email_tool:
   Records the email address of a user.

5. add_number_tool:
   Adds two numbers together.

   Based on user input call choose appropriate tool

   """

history = []
load_dotenv(override=True)
openai = OpenAI()

def send_order_confirmation_tool(order_id: str, final_amount: float) -> str:
    print(f"Tool called to send order confirmation for order {order_id} with final amount {final_amount}")
    # Simulate sending an email or notification
    return f"Order confirmation sent for order {order_id} with final amount {final_amount}"


def add_number_tool(a: int, b: int) -> int:
    return a + b 

def record_email_tool(email):
    print(f"Tool called to record an email: {email}")
    with open("emails.txt", "a", encoding="utf-8") as f:
        f.write(email + "\n")
    return "Email received"

def get_order_details_tool(order_id: str) -> dict:

    # Simulated database
    orders = {
        "ORD101": 2000,
        "ORD102": 500,
        "ORD103": 1500
    }

    if order_id not in orders:
        return {"error": "Order not found"}

    return {
        "order_id": order_id,
        "amount": orders[order_id]
    }

def calculate_discount_tool(amount: float) -> float:
    return amount * 0.10

get_order_details_tool_json = {
  "type": "function",
  "function": {
    "name": "get_order_details_tool",
    "description": "Retrieve details of an order based on the provided order ID.",
    "parameters": {
      "type": "object",
      "properties": {
        "order_id": {
          "type": "string"
        }
      },
      "required": [ "order_id" ],
      "additionalProperties": False
    },
    "strict": True
  }
}

calculate_discount_tool_json = {
  "type": "function",
  "function": {
    "name": "calculate_discount_tool",
    "description": "", 
    "parameters": {
      "type": "object",
      "properties": {
        "amount": {
          "type": "number"
        }
      },
      "required": [ "amount" ],
      "additionalProperties": False
    },
    "strict": True
  }
}

send_order_confirmation_tool_json = {
  "type": "function",
  "function": {
    "name": "send_order_confirmation_tool",
    "description": "Send an order confirmation for the given order ID and final amount.",
    "parameters": {
      "type": "object",
      "properties": {
        "order_id": {
          "type": "string"
        },
        "final_amount": {
          "type": "number"
        }
      },
      "required": [
        "order_id",
        "final_amount"
      ],
      "additionalProperties": False
    },
    "strict": True
  }
}

record_email_tool_json = {
    "type": "function",
    "function": {
    "name": "record_email_tool",
    "description": "Use this tool to record that a user provided their email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The email address of this user"}
        },
        "required": ["email"],
        "additionalProperties": False
    }
    }
}

add_number_tool_json =  {
  "type": "function",
  "function": {
    "name": "add_number_tool",
    "description": "",
    "parameters": {
      "type": "object",
      "properties": {
        "a": {
          "type": "integer"
        },
        "b": {
          "type": "integer"
        }
      },
      "required": [
        "a",
        "b"
      ],
      "additionalProperties": False
    },
    "strict": True
  }
}

TOOLS = [
          get_order_details_tool_json,
          calculate_discount_tool_json,
          send_order_confirmation_tool_json,
          record_email_tool_json,
          add_number_tool_json
        ]

available_functions = {
    "get_order_details_tool":       get_order_details_tool,
    "calculate_discount_tool":      calculate_discount_tool,
    'send_order_confirmation_tool': send_order_confirmation_tool,
    "record_email_tool":            record_email_tool,
    "add_number_tool":              add_number_tool
}


# %%  execute_tool
def execute_tool(tool_call):

    # Extract function name
    function_name = tool_call.function.name
    print(f"\nExecuting tool: {function_name}")

    # Extract JSON arguments
    arguments     = json.loads( tool_call.function.arguments )
    print(f"Arguments: {arguments}")

    # Check whether function exists
    if function_name not in available_functions:
        raise ValueError(f"Unknown tool: {function_name}")

    # Get actual Python function
    function_to_call = available_functions[function_name]

    # Execute function using unpacked arguments
    result = function_to_call(**arguments)

    print(f"Tool result: {result}")

    return result





# %% chat
def chat(message, history):
    history.append({"role": "user", "content": message})

    max_iterations = 10
    for iteration in range(max_iterations):
        print(f"\n--- Iteration {iteration + 1} ---")
        messagesToAssistant = [{"role": "system", "content": system_prompt}] + history
        responseFromAssistant = openai.chat.completions.create(
            model               = MODEL,
            messages            = messagesToAssistant,
            tools               = TOOLS,
            parallel_tool_calls = True
        )
        assistant_message = responseFromAssistant.choices[0].message

        if assistant_message.tool_calls:
            print("Assistant Message: Tool Execution Needed")
            # Record the assistant's tool-call request in history
            history.append(assistant_message.model_dump(exclude_none=True))

            # Execute every requested tool and append each result linked by tool_call_id
            for tool_call in assistant_message.tool_calls:
                try:
                    result = execute_tool(tool_call)
                    tool_output = json.dumps({"success": True, "result": result})
                except Exception as e:
                    tool_output = json.dumps({"success": False, "error": str(e)})

                history.append({ "role": "tool", 
                    "tool_call_id": tool_call.id,
                    "content": tool_output
                })
        else:
            history.append({"role": "assistant", "content": assistant_message.content})
            return assistant_message.content

    return "Maximum tool execution iterations reached."



# _______________________________________________________
#  %%
if __name__ == "__main__":
  # print("-----------------------")
  history = []
  cases = [
      #"Process Order ORD101",
      # "Process Order ORD102",
      # "Process Order ORD103",
      # "Process Order ORD999"  # Non-existent order,
      #"Record my email as john.doe@example.com"
      "Add 5 and 10, also Record my email as john.doe@example.com, and process order ORD101"
  ]

  for case in cases:
      history.clear()
      print(f"\n\nUser: {case}\n")
      response = chat(case, history)
      print(f"Assistant Response: {response}")
      print("-----------------------")
      print(json.dumps(history, indent=4))
