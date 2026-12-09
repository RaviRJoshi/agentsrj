# Runner runs 'run' inside an async function. This is async.
import asyncio

from agents import Agent, Runner, trace
from dotenv import load_dotenv

load_dotenv(override=True)

async def run_joke(source: str = "C Programmers") -> str:
    print("Running joke...")
    
    MODEL = "gpt-5.4"
    SYSTEM_PROMPT = "You are a helpful assistant with an uncanny ability to tell programming jokes"
    
    with trace("Running joke "): 
        agent = Agent(  name         ="Joke Agent",
                        instructions =SYSTEM_PROMPT, 
                        model        =MODEL)
    result = await Runner.run(agent, f"Tell a joke about {source}")

    return result



async def main():
    print("Starting main...")
    joke_result = await run_joke("Python Developers")
    print("------------Joke result:------------\n", joke_result.final_output)
    print("------------Joke result:------------\n", joke_result)


 

asyncio.run(main())

