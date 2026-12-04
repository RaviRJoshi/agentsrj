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
    agent = Agent(name="Flow001", model=MODEL)

    sqlSession: SQLiteSession = SQLiteSession("Flow001")
    response = await Runner.run(agent, "Hi there. My name is Marty", session=sqlSession)
    print(response.final_output)

    response = await Runner.run(agent, "What's my name?", session=sqlSession)
    print(response.final_output)


    sqlSession.close()

if __name__ == "__main__":
    asyncio.run(main())
