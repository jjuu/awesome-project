import asyncio

from llama_index.llms.openai import OpenAI
from llama_index.core.llms import ChatMessage


llm = OpenAI()

messages = [
    ChatMessage(role="system", content="You are a helpful assistant."),
    ChatMessage(role="user", content="Tell me a joke."),
]

# chat_response = llm.chat(messages)
# print(chat_response)


async def main():
    stream_response = await llm.astream_chat(messages)
    async for token in stream_response:
        print(token.delta, end="", flush=True)

asyncio.run(main())
