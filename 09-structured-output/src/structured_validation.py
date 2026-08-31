import os

from anthropic import Anthropic

from src.schema import ExtractedDocument


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.parse(
    model="claude-haiku-4-5",
    max_tokens=300,
    messages=[
        {
            "role": "user",
            "content": """
Extract this invoice into the required structured fields.

Invoice Number: INV-16016
Date: 2026-09-06
Total: $1500.00
Currency: USD
Customer: Example Company

Then check whether the extracted information is consistent with
the source document.

Return the structured invoice information.
If information is missing, use null.
Do not invent information.
""",
        }
    ],
    output_format=ExtractedDocument,
)


document = response.parsed_output


if document.document_number == "INV-16016" and document.total_amount == 1500.00:
    validation = "ACCEPT"
else:
    validation = "HUMAN_REVIEW"


print(document)
print(f"validation={validation}")
