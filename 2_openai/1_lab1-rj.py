
import asyncio

from dotenv import load_dotenv
from openai.types.responses import ResponseTextDeltaEvent
from agents import Agent, Runner, result, trace, function_tool, SQLiteSession

load_dotenv(override=True)


async def run_joke(source: str = "C Programmers") -> str:
    print("Running joke...")
    
    MODEL = "gpt-5.4"
    SYSTEM_PROMPT = "You are a helpful assistant with an uncanny ability to tell programming jokes"
    
    with trace(f"Running joke "): 
        agent = Agent(  name="PC-Sircar", 
                        instructions=SYSTEM_PROMPT, 
                        model=MODEL)
    result = await Runner.run(agent, f"Tell a joke about {source}")

    return result



async def main():
    print("Starting main...")
    joke_result = await run_joke()

    print("------------Joke result:------------\n", joke_result.final_output)
    print("------------Joke result:------------\n", joke_result)


 

asyncio.run(main())

