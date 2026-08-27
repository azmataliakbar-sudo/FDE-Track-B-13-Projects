TEST_CASES = [
    {
        "name": "Missing information",
        "message": "My order #2001 hasn't arrived.",
        "expected": {
            "name": None,
            "order_id": "2001",
            "product": None,
            "issue": "delivery",
            "detail": "Order hasn't arrived",
        },
        "reason": "The order ID and delivery problem are present, but the customer name and product are not provided, so those fields are null.",
    },
    {
        "name": "Ambiguous information",
        "message": "Something is wrong with my order #2002.",
        "expected": {
            "name": None,
            "order_id": "2002",
            "product": None,
            "issue": "unclear",
            "detail": None,
        },
        "reason": "The customer says there is a problem but does not explain what the problem is, so the issue is unclear.",
    },
    {
        "name": "Unsupported information",
        "message": "My order #2003 arrived, but the box was wet.",
        "expected": {
            "name": None,
            "order_id": "2003",
            "product": None,
            "issue": "other",
            "detail": "The box was wet when it arrived.",
        },
        "reason": "The customer clearly describes a problem, but a wet box does not match the predefined delivery, damaged, or wrong_item categories, so it is other and the detail is preserved.",
    },
]


print("Edge Case Tests")
print("----------------")

for number, test in enumerate(TEST_CASES, start=1):
    print(f"\nTest {number}: {test['name']}")
    print("Customer message:", test["message"])
    print("Expected output:", test["expected"])
    print("Reason:", test["reason"])