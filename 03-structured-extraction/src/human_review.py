def needs_human_review(data):
    reasons = []

    if data.get("issue") == "unclear":
        reasons.append(
            "The issue is unclear and requires a human to determine the customer's problem."
        )

    if data.get("issue") == "other":
        reasons.append(
            "The issue is outside the predefined categories and should be reviewed."
        )

    if not data.get("order_id"):
        reasons.append(
            "The order ID is missing and may need human verification."
        )

    return reasons


test_cases = [
    {
        "name": "Clear delivery issue",
        "data": {
            "name": "Ali",
            "order_id": "3001",
            "product": "headphones",
            "issue": "delivery",
            "detail": "Order hasn't arrived",
        },
    },
    {
        "name": "Unclear issue",
        "data": {
            "name": None,
            "order_id": "3002",
            "product": None,
            "issue": "unclear",
            "detail": None,
        },
    },
    {
        "name": "Other issue",
        "data": {
            "name": "Sara",
            "order_id": "3003",
            "product": "laptop",
            "issue": "other",
            "detail": "Missing accessories",
        },
    },
]


print("Human Review Check")
print("------------------")

for number, test in enumerate(test_cases, start=1):
    print(f"\nTest {number}: {test['name']}")
    print("Structured data:", test["data"])

    reasons = needs_human_review(test["data"])

    if reasons:
        print("Human Review: REQUIRED")
        for reason in reasons:
            print("Reason:", reason)
    else:
        print("Human Review: NOT REQUIRED")
        print("Reason: The extracted issue is clear and no review condition was triggered.")