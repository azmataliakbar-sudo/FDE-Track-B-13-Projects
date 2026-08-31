import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


max_retries = 2


for attempt in range(1, max_retries + 2):

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=100,
        messages=[
            {
                "role": "user",
                "content": """
Review this invoice extraction.

Invoice Number: INV-17017
Extracted Total: $1200.00
Source Total: $1000.00

The extracted total does not match the source total.

Return exactly:
CORRECT
or
INCORRECT
""",
            }
        ],
    )

    result = response.content[0].text.strip()

    print(f"Attempt {attempt}: {result}")

    if result == "CORRECT":
        print("Validation passed.")
        break

    if attempt > max_retries:
        print("Retry limit reached → HUMAN_REVIEW")
        break