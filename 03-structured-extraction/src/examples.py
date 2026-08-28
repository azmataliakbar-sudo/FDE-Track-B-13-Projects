FEW_SHOT_EXAMPLES = [
    {
        "message": "My order #1001 hasn't arrived.",
        "output": {
            "order_id": "1001",
            "issue": "delivery",
            "detail": "Order hasn't arrived",
        },
        "reason": "The customer clearly says the order has not arrived, so the issue is delivery.",
    },
    {
        "message": "My order #1002 arrived, but it has missing accessories.",
        "output": {
            "order_id": "1002",
            "issue": "other",
            "detail": "Customer received an item with missing accessories",
        },
        "reason": "The customer clearly describes a problem, but it does not match the predefined delivery, damaged, or wrong_item categories, so it is other.",
    },
    {
        "message": "My order #1003 has a problem.",
        "output": {
            "order_id": "1003",
            "issue": "unclear",
            "detail": None,
        },
        "reason": "The customer says there is a problem but does not explain what the problem is, so the issue is unclear.",
    },
]


print("Few-Shot Examples")
print("------------------")

for number, example in enumerate(FEW_SHOT_EXAMPLES, start=1):
    print(f"\nExample {number}")
    print("Customer message:", example["message"])
    print("Expected output:", example["output"])
    print("Reason:", example["reason"])