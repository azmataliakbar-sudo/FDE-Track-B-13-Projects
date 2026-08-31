import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": """
# Validate this invoice information. (Instructions)
# (All Below Is Document/data)
Invoice Number: INV-6006

Line items:
Software license: $500
Support: $400
Training: $300

Stated Total: $1,000

Calculate the line-item total and compare it with the stated total. # (Task)

(Below Is Output requirements)
Return:
- calculated_total
- stated_total
- conflict_detected

Do not assume the stated total is correct. # (Task)
""",
        }
    ],
)


print(response.content[0].text)

# Claude performed the calculation and comparison.
# That is exactly the lesson: Python is the wrapper; the natural-language content inside messages is what Claude reads and acts upon.