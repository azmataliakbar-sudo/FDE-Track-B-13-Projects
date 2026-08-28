from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from refined.order_processor import OrderProcessor


examples = [
    {
        "name": "Valid order",
        "order": [
            {"name": "Keyboard", "price": 50, "quantity": 2}
        ],
        "expected": 100,
    },
    {
        "name": "Zero price",
        "order": [
            {"name": "Keyboard", "price": 0, "quantity": 2}
        ],
        "expected": "reject",
    },
    {
        "name": "Zero quantity",
        "order": [
            {"name": "Keyboard", "price": 50, "quantity": 0}
        ],
        "expected": "reject",
    },
    {
        "name": "Infinite price",
        "order": [
            {"name": "Keyboard", "price": float("inf"), "quantity": 1}
        ],
        "expected": "reject",
    },
]


for example in examples:
    try:
        result = OrderProcessor.process_order(example["order"])

        if example["expected"] == "reject":
            print(f"{example['name']}: FAIL - expected rejection")
        elif result == example["expected"]:
            print(f"{example['name']}: PASS - result = {result}")
        else:
            print(
                f"{example['name']}: FAIL - "
                f"expected {example['expected']}, got {result}"
            )

    except ValueError:
        if example["expected"] == "reject":
            print(f"{example['name']}: PASS - correctly rejected")
        else:
            print(f"{example['name']}: FAIL - unexpected rejection")