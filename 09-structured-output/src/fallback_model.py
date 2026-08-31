import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


primary_response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=100,
    messages=[
        {
            "role": "user",
            "content": """
Extract the total from this invoice.

Invoice Number: INV-18018
Total: $2,500.00

Return only the total amount.
""",
        }
    ],
)

primary_result = primary_response.content[0].text.strip()

print(f"Primary model result: {primary_result}")


# Simulate validation failure.
validation_passed = False


if not validation_passed:
    print("Primary result failed validation.")
    print("Using fallback model...")

    fallback_response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=100,
        messages=[
            {
                "role": "user",
                "content": """
Extract the total from this invoice.

Invoice Number: INV-18018
Total: $2,500.00

Return only the total amount.
""",
            }
        ],
    )

    fallback_result = fallback_response.content[0].text.strip()

    print(f"Fallback model result: {fallback_result}")