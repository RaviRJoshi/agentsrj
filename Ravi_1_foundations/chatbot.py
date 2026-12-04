from openai import OpenAI

client = OpenAI()

MODEL = "gpt-5.5"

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

    if user_input.lower() == "exit" or not user_input:
        print("Chat ended.")
        break

    # Append user message to history
    messages.append({"role": "user", "content": user_input})

    response = client.responses.create( model=MODEL, input=messages)
    assistant_message = response.output_text

    print(f"\nAssistant: {assistant_message}\n")
    messages.append({"role": "assistant", "content": assistant_message})

    usage = response.usage

    # Core token counts
    input_tokens = usage.input_tokens
    output_tokens = usage.output_tokens
    total_tokens = usage.total_tokens

    # Cached and cache-write tokens (nested under input_tokens_details)
    cached_tokens = usage.input_tokens_details.cached_tokens if usage.input_tokens_details else 0
    cache_write_tokens = getattr(usage.input_tokens_details, "cache_write_tokens", 0) or 0

    # Reasoning tokens (nested under output_tokens_details)
    reasoning_tokens = usage.output_tokens_details.reasoning_tokens if usage.output_tokens_details else 0

    # Calculate uncached input tokens for billing
    uncached_input_tokens = input_tokens - cached_tokens

    print(f"Total Tokens: {total_tokens}")
    print(f"Input Tokens: {input_tokens} (Cached: {cached_tokens}, Uncached: {uncached_input_tokens})")
    print(f"Output Tokens: {output_tokens} (Reasoning: {reasoning_tokens})\n")
    # while end
