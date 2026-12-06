"""
1. What exactly is an Agent?
2. Understanding the important Agent attributes
    2.1 name
    2.2 instructions
        - Instructions can be dynamically generated.
    2.3 Model
        - The model determines the agent's capabilities and performance.
        - can create two agents with identical configurations but different models
    2.4 Tools
        - Tools enable the agent to perform specific tasks.
        - Giving an agent a tool does not mean that the tool will necessarily be called.
        - values (auto, required, none, specific tool name)
            - Use 'required' carefully. It forces tool selection, not necessarily selection 
            of the tool you would consider logically appropriate. 'auto' should suffice mostly.
    2.5 model_settings
        - The 'model' attribute tells the SDK which model to use
        - model_settings controls how that model is invoked. (temperature, top_p, tool_choice etc)
    2.6 output_type — an important feature provided by SDK.
        - This is particularly useful when building agents that interact with:
            - Databases
            - REST APIs
            - Business applications
            - Other Python functions
3. A few concepts beyond the basic attributes
    3.1 Agent is reusable
    3.2 Agent is not a conversation (does not maintain state between interactions)
    3.3 Context: dependency injection
        - The context is supplied during execution, not when creating the Agent

"""


from dataclasses import dataclass

from agents import Agent, ModelSettings, Runner
from pydantic import BaseModel

MODEL1 = "gpt-5.4"
MODEL2 = "gpt-5.5"

def get_instructions(context, agent):
    instructions = """
    You are a Python programming tutor. 
    Your student's name is Ravi Joshi

    Your responsibilities:
    1. Explain Python concepts clearly.
    2. Give practical examples.
    3. Avoid unnecessarily complicated explanations.
    4. Ask the student questions to check understanding. 
   """
    return instructions

def add_number_tool(a: int, b: int) -> int:
    return a + b 

def multiply_numbers_tool(a: int, b: int) -> int:
    return a * b

TOOLS = [add_number_tool, multiply_numbers_tool]

agent = Agent(
    name = "Python Tutor",
    instructions=get_instructions,
    model = MODEL1,
    tools = TOOLS,
    model_settings = ModelSettings(
                    tool_choice="required",
                    temperature=0.9,
                    top_p=0.95
                )
)



agent2 = Agent(
    name="Reasoning Agent",
    instructions="You are a helpful assistant.",
    model=MODEL2,
)

# ---------------------------------
# 2.6 output_type
class Person(BaseModel):
    name: str
    age: int
    occupation: str

agent3 = Agent (
    name="Person Extractor",
    instructions="Extract the person's information.",
    model=MODEL1,
    output_type=Person
)

# result = Runner.run_sync(agent3, "John Smith is 35 years old and works as a software engineer.")
# print(result.final_output)
# person = result.final_output
# print(person.name)
# print(person.age)
# print(person.occupation)
# End 2.6 output type -----------

# 3.3 Context: dependency injection
@dataclass
class UserContext:
    name:str
    account_id:int

context = UserContext(name="Ravi Joshi", account_id=12345)
agent4  = Agent[UserContext](name="Customer Agent", instructions="Help the customer, be polite and address him by name")

    # result = Runner.run_sync(agent4, "Help me with my account.", context=context)
    # print(result.final_output)
# End 3.3

if __name__=="__main__":
    result = Runner.run_sync(agent4, "Help me with my account.", context=context)
    print(result.final_output)