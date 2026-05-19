from llama_index.core.llms import ChatMessage, TextBlock, ImageBlock
from llama_index.llms.openai import OpenAI

llm = OpenAI(model="gpt-4o")

messages = [
    ChatMessage(
        role="user",
        blocks=[
            ImageBlock(path="image.jpg"),
            TextBlock(text="Describe the image in a few sentences."),
        ],
    )
]

resp = llm.chat(messages)
print(resp.message.content)


# The image depicts a vibrant blue bird perched on a branch adorned with delicate white blossoms. 
# The background features a bright blue sky with soft, fluffy clouds, creating a serene and picturesque scene. 
# The contrast between the bird's vivid color and the gentle hues of the flowers and sky adds to the image's tranquil beauty.

