from openai import OpenAI

client = OpenAI()

MODEL = "gpt-5.4-mini"

system_prompt = """
You are a helpful AI assistant.
Answer questions clearly and concisely.
Maintain context from the conversation.
"""

# Initialize conversation history
messages = [{"role": "system", "content": system_prompt}]

print("Chat started. Type 'exit' to quit.\n")

while True:
    # Get user input
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Chat ended.")
        break

    if not user_input:
        continue

    # Append user message to history
    messages.append({"role": "user", "content": user_input})

    # # Send complete conversation history to LLM
    # response = client.chat.completions.create(
    #     model=MODEL,
    #     messages=messages
    # )

    response = client.responses.create( model=MODEL, 
        input=messages, 
        response_format="message", 
        max_output_tokens=200
    )

    # Extract assistant response
    assistant_message = response.choices[0].message

    print(f"\nAssistant: {assistant_message.content}\n")

    # Append assistant response to history
    messages.append({"role": "assistant", "content": assistant_message.content})

    # Inspect prompt caching
    print("Total prompt tokens:", response.usage.prompt_tokens)

    print("Cached tokens:", response.usage.prompt_tokens_details.cached_tokens)

# while end
