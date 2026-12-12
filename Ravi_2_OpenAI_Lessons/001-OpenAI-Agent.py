
# Tool calling with an Agent

from dataclasses import dataclass

from agents import Agent, ModelSettings, Runner

MODEL = "gpt-5.6-luna"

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


agent = Agent(
    name = "Python Tutor",
    instructions=get_instructions,
    model = MODEL,
    model_settings = ModelSettings(
                    tool_choice="required",
                    temperature=0.9,
                    top_p=0.95
                )
)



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
