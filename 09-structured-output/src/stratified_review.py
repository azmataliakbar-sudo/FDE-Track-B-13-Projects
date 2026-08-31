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
Analyze these labelled extraction results.

Segment A — Standard invoices:
20 documents tested
19 correct
1 incorrect

Segment B — International invoices:
20 documents tested
12 correct
8 incorrect

Segment C — Purchase orders:
20 documents tested
19 correct
1 incorrect

Calculate the accuracy for each segment.

Then identify which segment should receive more human review.

Return:
- segment accuracies
- segment needing more review
- reason

Do not judge the system only by the overall accuracy.
Look at each segment separately.
""",
        }
    ],
)


print(response.content[0].text)