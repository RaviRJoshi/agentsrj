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

def dynamic_instructions(
    context: RunContextWrapper[CustomerContext],
    agent: Agent[CustomerContext]
) -> str:

    customer = context.context

    return f"""
    You are assisting {customer.name}.
    Account ID: {customer.account_id}.
    Subscription: {customer.subscription}.
    Account Balance: {customer.account_balance}.
    Answer the customer's questions.
    """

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

    You can answer questions about the customer's subscription.

    If the customer asks about their account balance,
    use the get_account_balance tool.

    Never invent an account balance.
    """,
    model="gpt-5.4",
    tools=[get_account_balance]
)

if __name__ == "__main__":
    customers = [john, mary]

    for customer in customers:
        print(f"\nCustomer: {customer.name}")
        result = Runner.run_sync(
            agent,
            "What account balance do I have?",
            context=customer
        )
        print(result.final_output)