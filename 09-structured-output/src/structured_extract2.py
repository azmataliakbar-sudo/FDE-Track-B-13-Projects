import os

from anthropic import Anthropic

from src.schema import ExtractedDocuments


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.parse(
    model="claude-haiku-4-5",
    max_tokens=400,
    messages=[
        {
            "role": "user",
            "content": """
# Extract the document information using the examples below.
Extract the information from ALL documents below.

FEW-SHOT EXAMPLE 1
Input:
Document Type: Invoice
Invoice Number: INV-1001
Date: 2026-08-31
Total: $1250.50
Customer: Example Company

Expected reasoning:
This is clearly an invoice. All available fields should be extracted.

FEW-SHOT EXAMPLE 2
Input:
Document Type: Purchase Order
Document Number: PO-2002
Date: 2026-09-01
Total: $750.00
Currency: USD
Customer: Another Company

Expected reasoning:
This is a purchase order, not an invoice. Preserve the document type exactly.

FEW-SHOT EXAMPLE 3
Input:
Document Type: Invoice
Invoice Number: INV-3003
Date: 08/09/26
Total: $1800.00
Customer: Unclear Customer

Expected reasoning:
The date is ambiguous because the format is not specified.
Do not guess the date. Return null for the date.

NOW EXTRACT THIS DOCUMENT

Document Type: Invoice
Invoice Number: INV-5005
Date: 08/09/26
Total: $1800.00
Customer: Unclear Customer

# Return one structured result.
# Use null when information cannot be determined reliably.
# Do not invent information.

Return exactly one structured result for each document.
Do not omit any document.
Use null only when a field is genuinely missing.
Do not invent information.
""",
        }
    ],
    output_format=ExtractedDocuments,
)


print(response.parsed_output)