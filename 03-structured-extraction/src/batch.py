MESSAGES = [
    "Hi, my name is Ali. My order #4001 hasn't arrived. I ordered headphones.",
    "My order #4002 arrived, but it has missing accessories.",
    "Something is wrong with my order #4003.",
]


def extract_customer_data(message):
    data = {
        "name": None,
        "order_id": None,
        "product": None,
        "issue": None,
        "detail": None,
    }

    if "name is " in message:
        data["name"] = message.split("name is ")[1].split(".")[0]

    if "order #" in message:
        data["order_id"] = message.split("order #")[1].split(" ")[0]

    if "ordered " in message:
        data["product"] = message.split("ordered ")[1].split(".")[0]

    if "hasn't arrived" in message:
        data["issue"] = "delivery"
        data["detail"] = "Order hasn't arrived"

    elif "missing accessories" in message:
        data["issue"] = "other"
        data["detail"] = "Customer received an item with missing accessories"

    else:
        data["issue"] = "unclear"
        data["detail"] = None

    return data


print("Batch Structured Extraction")
print("----------------------------")

for number, message in enumerate(MESSAGES, start=1):
    result = extract_customer_data(message)

    print(f"\nTest {number}")
    print("Customer message:", message)
    print("Extracted data:", result)

    if result["issue"] == "unclear":
        print("Human Review: REQUIRED")
        print("Reason: The issue is unclear.")
    elif result["issue"] == "other":
        print("Human Review: REQUIRED")
        print("Reason: The issue is outside the predefined categories.")
    else:
        print("Human Review: NOT REQUIRED")
        print("Reason: The issue is clearly identified.")