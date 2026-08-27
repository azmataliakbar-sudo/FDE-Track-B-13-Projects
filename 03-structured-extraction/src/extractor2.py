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

    return data


print("Structured Extraction - Version 2")
print("----------------------------------")

# message = "Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones."

message = "Hi, my name is Ali. My order #1001 arrived, but it has missing accessories. I ordered wireless headphones."

print("Customer message:", message)

extracted_data = extract_customer_data(message)

print("\nExtracted data:")
print(extracted_data)