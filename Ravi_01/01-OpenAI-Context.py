from dataclasses import dataclass

from agents import Agent, RunContextWrapper, Runner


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
    Answer the customer's questions.
    """


agent = Agent[CustomerContext](
    name="Customer Support",
    instructions=dynamic_instructions,
    model="gpt-5.4"
)

if __name__ == "__main__":
    result = Runner.run_sync(
        agent,
        "What account balance do I have?",
        context=john
    )
    print(result.final_output)
    # This returns no answer as we didn't bundle balance
    # in the dynamic instructions
