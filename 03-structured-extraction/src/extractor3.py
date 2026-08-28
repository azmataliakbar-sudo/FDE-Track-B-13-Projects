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


print("Structured Extraction - Version 3")
print("----------------------------------")

test_messages = [
    "Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.",
    "Hi, my name is Sara. My order #1002 arrived, but it has missing accessories. I ordered a laptop.",
    "Hi, my order #1003 has a problem.",
    "Hi, my order #1004 hasn't arrived. I ordered a phone.",
    "Hi, my name is Ahmed. I ordered a tablet.",
    "Hi, my name is Fatima. My order #1006 hasn't arrived.",
    "Hi, my name is Bilal. My order #1007. I ordered a keyboard.",
]

for number, message in enumerate(test_messages, start=1):
    print(f"\nTest {number}")
    print("Customer message:", message)
    print("Extracted data:")
    print(extract_customer_data(message))