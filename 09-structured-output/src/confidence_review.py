import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=150,
    messages=[
        {
            "role": "user",
            "content": """
Review this extracted invoice information and decide whether it
should be automatically accepted or sent to a human reviewer.

Invoice Number: INV-11011
Date: 2026-09-03
Total: $2500.00
Currency: USD
Customer: Unknown

The customer name could not be reliably identified from the source.

Return:
- decision
- reason

Use:
- ACCEPT when the information is sufficiently reliable.
- HUMAN_REVIEW when an important field is uncertain.

Do not invent missing information.
""",
        }
    ],
)


print(response.content[0].text)