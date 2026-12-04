# This code uses deepseek-flash model hence tracing is disabled   
# To revert to the original code using gpt-5.4 model, change model name and enable tracing.
import os

from agents import (
    Agent,
    OpenAIChatCompletionsModel,
    Runner,
    set_tracing_disabled,
    trace,
)
from openai import AsyncOpenAI

set_tracing_disabled(True)

deepseek_model = OpenAIChatCompletionsModel(
    model="deepseek-flash",
    openai_client=AsyncOpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com",
    ),
)


def run_joke(source: str = "C Programmers") -> str:
    print("Running joke...")
    
#    MODEL = "gpt-5.4"
    SYSTEM_PROMPT = "You are a helpful assistant with an uncanny ability to tell programming jokes"
    
    with trace("Running joke "): 
        agent = Agent(  name         = "Joke Agent",
                        instructions = SYSTEM_PROMPT, 
                        model        = deepseek_model)
    result = Runner.run_sync(agent, f"Tell a joke about {source}")

    return result



def main():
    print("Starting main...")

    jokes_about = [
        ("Donald Trump"),
        ("Python Developers"),
        ("Java Developers"),
        ("C Programmers"),
        ("JavaScript Developers"),
        ("Ruby Developers"),
        ("PHP Developers"),
        ("Go Developers"),
        ("Rust Developers"),
        ("Swift Developers"),
        ("Kotlin Developers"),
        ("Perl Developers"),
        ("Haskell Developers"),
        ("Scala Developers"),
        ("Clojure Developers"),
        ("Elixir Developers"),
        ("Erlang Developers"),
        ("F# Developers"),
        ("OCaml Developers"),
        ("R Developers"),
    ]

    for joke in jokes_about:
        joke_result = run_joke(joke)
        print("------------joke_result.final_output:------------\n", joke_result.final_output)
        # print("------------joke_result:------------\n", joke_result)



 

if __name__ == "__main__":
    main()
