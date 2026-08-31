import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=250,
    messages=[
        {
            "role": "user",
            "content": """
Decide whether each failed extraction should be retried.

CASE 1
Extracted total: $1,200
Source:
Item 1: $500
Item 2: $400
Item 3: $100
Stated Total: $1,000

Problem:
The calculated total does not match the stated total.
This can be corrected by recalculating from the source.

CASE 2
Extracted customer: null
Source:
Invoice Number: INV-12012
Date: 2026-09-05
Total: $900
Customer: [not present in the document]

Problem:
The customer field is missing from the source.
A retry cannot discover information that does not exist.

For each case return:
- case
- decision
- reason

Use only:
RETRY
DO_NOT_RETRY
""",
        }
    ],
)


print(response.content[0].text)