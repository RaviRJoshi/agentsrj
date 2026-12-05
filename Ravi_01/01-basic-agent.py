import asyncio

from agents import Agent, Runner
from agents.decorators import tool


@tool
def get_weather(city: str):
    """Get Your City's weather"""
    return f"The weather in you {city} is sunny."

TOOLS = [get_weather]
MODEL = "gpt-5.4"
instructions= "Return weather of the city"
#instructions= "Always respond in Haiku form"

agent = Agent (
    name = "Haiku Agent",
    instructions=instructions,
    model = MODEL,
    tools = TOOLS
)

async def main():
    result = await Runner.run(agent, "Bangalore")
    print(result)
    return result

if __name__=="__main__":
    asyncio.run(main())