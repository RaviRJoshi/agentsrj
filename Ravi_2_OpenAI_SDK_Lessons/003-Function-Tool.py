from dataclasses import dataclass

from agents import Agent, RunContextWrapper, Runner, function_tool


@dataclass
class CustomerContext:
    name: str
    account_id: int
    subscription: str
    account_balance: float

john = CustomerContext(
    name="John",
    account_id=101,
    subscription="Premium",
    account_balance=1000.0
)

mary = CustomerContext(
    name="Mary",
    account_id=202,
    subscription="Basic",
    account_balance=500.0
)

@function_tool
def get_account_subscription(ctx: RunContextWrapper[CustomerContext]) -> str:
    """Retrieve the current customer's account subscription."""
    customer = ctx.context
    print(f"\n[TOOL] Retrieving subscription for {customer.name}")
    return customer.subscription

@function_tool
def get_account_balance(
    ctx: RunContextWrapper[CustomerContext]
) -> float:
    """Retrieve the current customer's account balance."""
    customer = ctx.context
    print(f"\n[TOOL] Retrieving balance for {customer.name}")
    return customer.account_balance

agent = Agent[CustomerContext](
    name="Customer Support",
    instructions="""
    You are a helpful customer support agent.

    You can answer questions about the customer's account information.

    If the customer asks about their account balance, use the get_account_balance tool.
    If the customer asks about their subscription, use the get_account_subscription tool.
    Never invent an account balance or subscription information.
    """,
    model="gpt-5.4",
    tools=[get_account_balance, get_account_subscription]
)

if __name__ == "__main__":
    customers = [john, mary]

    for customer in customers:
        print("+++++++++++++++++++++++++++++++")
        print(f"\nCustomer: {customer.name}")
        result = Runner.run_sync(
            agent,
            "What subscription do I have?",
            context=customer
        )
        print(result.final_output)
        result = Runner.run_sync(
            agent,
            "What is my account balance?",
            context=customer
        )
        print(result.final_output)
        result = Runner.run_sync(
            agent,
            "What is my subscription and account balance?",
            context=customer
        )
        print(result.final_output)        
