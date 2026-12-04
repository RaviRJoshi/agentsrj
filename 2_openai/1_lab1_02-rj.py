#!/usr/bin/env python
# coding: utf-8

# The imports


import asyncio
import json
import logging
import os
import requests
from dotenv import load_dotenv
from openai.types.responses import ResponseTextDeltaEvent
from agents import Agent, Runner, trace, function_tool, SQLiteSession
from pushover import pushover_push

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s", force=True)
log = logging.getLogger(__name__)


load_dotenv(override=True)
MODEL = "gpt-5.4"
SYSTEM_PROMPT = "You are a helpful assistant"


async def main():
    agent = Agent(name="Assistant", model=MODEL)


    first = await Runner.run(agent, "My name is Marty")
    print(first)
    print("\n----------------\n")

    history = first.to_input_list()
    history.append({"role": "user", "content": "What is my name?"})

    second = await Runner.run(agent, history)
    print(second.final_output)
    print("\n----------------\n")

if __name__ == "__main__":
    asyncio.run(main())
