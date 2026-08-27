def normalize_order_id(order_id):
    if order_id is None:
        return None

    return order_id.strip().strip(".,!?;:")


TEST_CASES = [
    {
        "message": "My order #4001.",
        "input": "4001.",
        "expected": "4001",
        "reason": "The period is sentence punctuation, not part of the order ID, so it is removed.",
    },
    {
        "message": "My order #4002",
        "input": "4002",
        "expected": "4002",
        "reason": "There is no surrounding punctuation, so the order ID remains unchanged.",
    },
    {
        "message": "My order #4003!",
        "input": "4003!",
        "expected": "4003",
        "reason": "The exclamation mark is surrounding punctuation, not part of the order ID, so it is removed.",
    },
    {
        "message": "No order ID was provided.",
        "input": None,
        "expected": None,
        "reason": "No order ID is provided, so the input is None. The function correctly keeps the value as None instead of inventing an order ID. Because the expected output and actual output are both None, the test passes.",
    },
]


print("Order ID Normalization")
print("----------------------")

for number, test in enumerate(TEST_CASES, start=1):
    result = normalize_order_id(test["input"])

    print(f"\nTest {number}")
    print("Customer message:", test["message"])
    print("Input order_id:", repr(test["input"]))
    print("Expected output:", repr(test["expected"]))
    print("Actual output:", repr(result))
    print("Reason:", test["reason"])

    if result == test["expected"]:
        print("Result: PASSED")
    else:
        print("Result: FAILED")