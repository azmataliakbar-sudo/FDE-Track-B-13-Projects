import os

from anthropic import Anthropic


client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"],
)


documents = [
    {
        "custom_id": "invoice-8008",
        "text": """
Invoice Number: INV-8008
Date: 2026-08-31
Total: $450.00
Currency: USD
""",
    },
    {
        "custom_id": "invoice-9009",
        "text": """
Invoice Number: INV-9009
Date: 2026-09-01
Total: $725.50
Currency: USD
""",
    },
    {
        "custom_id": "invoice-10010",
        "text": """
Invoice Number: INV-10010
Date: 2026-09-02
Total: $1200.00
Currency: EUR
""",
    },
]


for document in documents:
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=100,
        messages=[
            {
                "role": "user",
                "content": f"""
Extract the invoice information.

Document ID: {document["custom_id"]}

{document["text"]}

Return:
- document_id
- invoice_number
- date
- total
- currency
""",
            }
        ],
    )

    print(f'\n{document["custom_id"]}:')
    print(response.content[0].text)