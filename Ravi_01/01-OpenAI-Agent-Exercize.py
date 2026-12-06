
from typing import Literal

from agents import Agent, ModelSettings, Runner
from pydantic import BaseModel

MODEL = "gpt-5.4"

instructions = """
You are a poet who writes Haiku.

You support these moods:
happy, sad, humorous, inspirational.

Rules:
1. If the user specifies a supported mood, use it.
2. If the user specifies an unsupported mood, return mood='unknown'.
3. If the user does not specify a mood, choose one of the four supported moods.
4. Always ensure the poem reflects the selected mood.
"""

class Poem(BaseModel):
    poem:str
    mood:Literal[ "happy", "sad", "humorous", "inspirational", "unknown"]

agent = Agent(
    name = "Poet",
    instructions=instructions,
    model = MODEL,
    output_type = Poem,
    model_settings=ModelSettings(
        temperature=0.8
    )
)


if __name__=="__main__":
    poem_request_cases = [
        "Generate a haiku about autumn leaves in happy mood.",
        "Generate a haiku about autumn leaves in sad mood.",
        "Generate a haiku about autumn leaves in angry mood.",
        "Generate a haiku about autumn leaves. Do not specify a mood."
    ]
    for poem_request in poem_request_cases:
        result = Runner.run_sync(agent, poem_request)
        poem = result.final_output
        print("___________________________")
        print("Poem: " + poem.poem)
        print("Mood: " + poem.mood)
