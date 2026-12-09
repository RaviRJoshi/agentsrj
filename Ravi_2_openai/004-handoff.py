
import asyncio

from agents import Agent, Runner

# 1. Specialist agent: Billing
billing_agent = Agent(
    name="Billing Agent",
    handoff_description="Handles invoices, payments, refunds and billing questions.",
    instructions="""
    You are a billing specialist.
    Answer questions related to invoices, payments and refunds.
    Keep your answers concise.
    """
)

# 2. Specialist agent: Customer Support
support_agent = Agent(
    name="Customer Support Agent",
    handoff_description="Handles product issues, troubleshooting and general customer support.",
    instructions="""
    You are a customer support specialist.
    Help users with product issues and troubleshooting.
    Keep your answers concise.
    """
)

# 3. Triage agent
triage_agent = Agent(
    name="Triage Agent",
    instructions="""
    You are a customer service triage agent.

    Analyze the user's request.

    - For billing, invoices, payments or refunds,
      hand off to the Billing Agent.

    - For product issues or troubleshooting,
      hand off to the Customer Support Agent.

    Do not answer specialist questions yourself.
    Route them to the appropriate agent.
    """,
    handoffs=[billing_agent, support_agent]
)

# 4. Run
def main():
    cases2 = [
        "I was charged twice for my subscription. Can you help?",
        "My application crashes whenever I open the dashboard.",
        "I need a refund for my last payment."
    ]
    cases = [
        "I was charged twice for my subscription. Can you help?",
        "My app keeps crashing when I try to open it.",
        "I need a refund for my last purchase.",
        "How do I reset my password?",
        "I use Windows which keeps crashing. Should I switch to Linux?"
    ]

    for case in cases2:
        print("\n---")
        print(f"User: {case}")
        result = Runner.run_sync(triage_agent, case)
        print("Handled by:", result.last_agent.name)
#        print("Response:", result.final_output)


if __name__ == "__main__":
    main()