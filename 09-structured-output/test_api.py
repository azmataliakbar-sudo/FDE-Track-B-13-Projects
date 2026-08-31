import os
from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)

response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=50,
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: Project 9 API test successful."
        }
    ],
)

print(response.content[0].text)
