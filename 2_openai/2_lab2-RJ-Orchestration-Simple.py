import asyncio

from agents import Agent, Runner
from dotenv import load_dotenv

load_dotenv(override=True)

# https://openai.github.io/openai-agents-python/multi_agent/


MODEL_NAME = "gpt-5.4"

instructions = """
You are a sales agent working for ComplAI, a company that provides a SaaS tool for ensuring SOC2 
compliance and preparing for audits, powered by AI. You write emails.
The person you are addressing is 'Scott Letterman', and your name is 'John Walker'
"""

async def main():
    instructions1 = instructions + "Your email style is professional, serious, with gravitas and credibility."
    instructions2 = instructions + "Your email style is witty, engaging, and humorous."
    instructions3 = instructions + "Your email style is concise, to the point, in the style of a busy senior executive."

    sales_agent1 = Agent(name="Professional Sales Agent", instructions=instructions1, model=MODEL_NAME)
    sales_agent2 = Agent(name="Humorous Sales Agent", instructions=instructions2, model=MODEL_NAME)
    sales_agent3 = Agent(name="Executive Sales Agent", instructions=instructions3, model=MODEL_NAME)

    message = "Write a sales email"

    results = await asyncio.gather(
        Runner.run(sales_agent1, message),
        Runner.run(sales_agent2, message),
        Runner.run(sales_agent3, message)
)

    agents = [
        "Professional Sales Agent",
        "Humorous Sales Agent",
        "Executive Sales Agent"
    ]

    for agent,result in zip(agents, results):
        print(f"\n\n{'=' * 60}")
        print(f"{agent}: \n{result.final_output}")
# end main

if __name__ == "__main__":
    asyncio.run(main())