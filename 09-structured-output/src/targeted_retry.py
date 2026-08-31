import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


original_extraction = {
    "invoice_number": "INV-7007",
    "calculated_total": 1200.00,
    "stated_total": 1000.00,
    "conflict_detected": True,
}

validation_error = (
    "The calculated total is $1200.00, but the stated total is $1000.00. "
    "The totals conflict. Re-check the source information."
)


response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": f"""
Correct the extraction using the original result and validation error.

Original extraction:
{original_extraction}

Validation error:
{validation_error}

Re-check the source information below:

Invoice Number: INV-7007
Item 1: Software license — $500
Item 2: Support — $400
Item 3: Training — $100
Stated Total: $1000

Return:
- invoice_number
- corrected_calculated_total
- stated_total
- conflict_detected

Do not change values unless the source information supports the correction.
""",
        }
    ],
)


print(response.content[0].text)