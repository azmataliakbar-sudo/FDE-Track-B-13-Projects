import os

from anthropic import Anthropic
from anthropic._exceptions import AuthenticationError


client = Anthropic(
    api_key="invalid-test-key",
)


try:
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=50,
        messages=[
            {
                "role": "user",
                "content": "Say hello.",
            }
        ],
    )

    print(response.content[0].text)

except AuthenticationError:
    print("Anthropic authentication failed.")
    print("Check the API key and try again.")