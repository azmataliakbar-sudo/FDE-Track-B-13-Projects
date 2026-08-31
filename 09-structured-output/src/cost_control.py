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
Decide whether another LLM API call is necessary for each case.

CASE 1
Extraction:
Invoice Number: INV-13013
Total: $500.00
Validation: All fields match the source.

CASE 2
Extraction:
Invoice Number: INV-14014
Total: $1,200.00
Validation:
Source items total $1,000.00.
The source contains all required values, so the result can be corrected.

CASE 3
Extraction:
Invoice Number: INV-15015
Customer: null
Validation:
The customer name is not present anywhere in the source document.

For each case return:
- case
- action
- reason

Use only:
NO_API_CALL
RETRY_WITH_LLM
DO_NOT_RETRY
""",
        }
    ],
)


print(response.content[0].text)