import asyncio

from llama_index.core.workflow import Context
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI


# Define a simple calculator tool
def multiply(a: float, b: float) -> float:
    """Useful for multiplying two numbers."""
    return a * b


# Create an agent workflow with our calculator tool
agent = FunctionAgent(
    tools=[multiply],
    llm=OpenAI(model="gpt-4o-mini"),
    system_prompt="You are a helpful assistant that can multiply two numbers.",
)


async def main():
    # create context
    ctx = Context(agent)

    # Run the agent
    resp1 = await agent.run("My name is Logan", ctx=ctx)
    print(str(resp1))

    resp2 = await agent.run("What is my name?", ctx=ctx)
    print(str(resp2))



# Run the agent
if __name__ == "__main__":
    asyncio.run(main())
    
    print('Done..')