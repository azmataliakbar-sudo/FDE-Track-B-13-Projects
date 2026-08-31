import os

from anthropic import Anthropic

from src.schema import ExtractedDocuments


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


response = client.messages.parse(
    model="claude-haiku-4-5",
    max_tokens=500,
    messages=[
        {
            "role": "user",
            "content": """
Extract the information from all four invoices.

INVOICE 1
Invoice Number: INV-1001
Date: 2026-08-31
Total: $1250.50
Customer: Example Company

INVOICE 2
Invoice Number: INV-2002
Total: $750.00
Customer: Another Company

INVOICE 3
Document Type: Invoice
Document Type Detail: Software Subscription Invoice
Invoice Number: INV-3003
Date: 2026-09-01
Total: $2499.99
Currency: EUR
Customer: Global Software Ltd
Summary: Annual software subscription invoice for enterprise services.

DOCUMENT 4
Document Type: Purchase Order
Document Number: PO-4004
Date: 2026-09-02
Total: $3200.00
Currency: USD
Customer: Example Company
Summary: Purchase order for office equipment.

Return one structured result for each document.
Use null only when information is genuinely missing.
Do not invent information.
""",
        }
    ],
    output_format=ExtractedDocuments,
)


print(response.parsed_output)