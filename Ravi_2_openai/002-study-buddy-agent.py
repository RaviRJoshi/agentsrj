"""A small study-buddy agent built with the OpenAI Python SDK.

An agent here is three pieces:

1. Instructions — who the model is and when to use tools.
2. Tools — ordinary Python functions the model can ask us to run.
3. A loop — send the chat to the model, run any tool it requests,
   send the result back, and stop when it replies in plain text.

The model never runs the tools itself. It only names a function and
arguments. This script runs the function and returns the result.

Try it:

    python Ravi_2_openai/002-study-buddy-agent.py
    python Ravi_2_openai/002-study-buddy-agent.py "Quiz me on tool calls"
"""

from __future__ import annotations

import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.4")
MAX_TURNS = 8

# Local study notes. The model must call lookup_note instead of guessing.
NOTES = {
    "agent": (
        "An agent is a model plus tools plus a loop. The model decides "
        "the next step. Your code runs tools and feeds results back."
    ),
    "tool call": (
        "A tool call is the model's request to run a function. It includes "
        "a name, a JSON argument object, and a call id you must echo back."
    ),
    "instructions": (
        "Instructions are the standing rules for the agent. They stay "
        "separate from the user's messages and apply on every turn."
    ),
}

QUIZ = [
    {
        "id": "q1",
        "prompt": "Who actually runs a tool: the model, or your Python code?",
        "accept": ["python", "your code", "the code", "our code", "the script"],
    },
    {
        "id": "q2",
        "prompt": "What three pieces make up the agent in this file?",
        "accept": ["instructions", "tools", "loop"],
    },
]


def lookup_note(topic: str) -> str:
    """Return a study note, or the list of topics when nothing matches."""
    key = topic.strip().lower()
    if key in NOTES:
        return NOTES[key]
    known = ", ".join(NOTES)
    return f"No note for {topic!r}. Known topics: {known}."


def grade_answer(question_id: str, answer: str) -> str:
    """Grade a short answer against the quiz key. The model does not grade."""
    item = next((q for q in QUIZ if q["id"] == question_id), None)
    if item is None:
        ids = ", ".join(q["id"] for q in QUIZ)
        return f"Unknown question {question_id!r}. Use one of: {ids}."
    text = answer.strip().lower()
    hits = [word for word in item["accept"] if word in text]
    if question_id == "q2":
        ok = len(hits) == len(item["accept"])
    else:
        ok = bool(hits)
    verdict = "correct" if ok else "incorrect"
    return json.dumps({"verdict": verdict, "question_id": question_id})


def list_quiz() -> str:
    """Return the quiz prompts without the answer key."""
    public = [{"id": q["id"], "prompt": q["prompt"]} for q in QUIZ]
    return json.dumps(public)


TOOLS = [
    {
        "type": "function",
        "name": "lookup_note",
        "description": "Look up a short study note by topic.",
        "parameters": {
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "Topic name, such as 'agent' or 'tool call'.",
                }
            },
            "required": ["topic"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "list_quiz",
        "description": "List quiz questions. Does not include answers.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "grade_answer",
        "description": "Grade the learner's answer. Always use this before saying if they are right.",
        "parameters": {
            "type": "object",
            "properties": {
                "question_id": {"type": "string", "description": "Quiz id, such as q1."},
                "answer": {"type": "string", "description": "The learner's answer."},
            },
            "required": ["question_id", "answer"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]

FUNCTIONS = {
    "lookup_note": lookup_note,
    "list_quiz": list_quiz,
    "grade_answer": grade_answer,
}

INSTRUCTIONS = """
You are a study buddy for people learning how AI agents work.
Use lookup_note for definitions. Do not invent notes.
When the user wants a quiz, call list_quiz, ask one question, then wait.
When they answer, call grade_answer and then explain the result in one or two sentences.
Keep replies short.
""".strip()


def chat(client: OpenAI, user_message: str, history: list) -> str:
    """One user turn: call the model until it stops requesting tools."""
    history.append({"role": "user", "content": user_message})

    for turn in range(1, MAX_TURNS + 1):
        response = client.responses.create(
            model=MODEL,
            instructions=INSTRUCTIONS,
            tools=TOOLS,
            input=history,
        )
        # Keep the model's output (text and tool calls) in the transcript.
        history.extend(response.output)

        tool_calls = [item for item in response.output if item.type == "function_call"]
        if not tool_calls:
            return response.output_text

        for call in tool_calls:
            arguments = json.loads(call.arguments or "{}")
            print(f"  tool {call.name}({arguments})  [turn {turn}]")
            try:
                result = FUNCTIONS[call.name](**arguments)
            except (KeyError, TypeError) as exc:
                result = f"Tool error: {exc}" 
            
            history.append(
                {
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": str(result),
                }
            )

    return "Stopped: the agent used too many tool turns."


def main() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        sys.exit("Set OPENAI_API_KEY, then run this file again.")

    client = OpenAI()
    history: list = []

    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        print(chat(client, question, history))
        return

    print("Study buddy. Ask about 'agent', 'tool call', or 'instructions'.")
    print("Or say 'quiz me'. Blank line exits.\n")
    while True:
        try:
            question = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not question:
            return
        print("buddy>", chat(client, question, history))
        print()


if __name__ == "__main__":
    main()
