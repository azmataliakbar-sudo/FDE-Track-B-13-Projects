ISSUE_CATEGORIES = [
    "delivery",
    "damaged",
    "wrong_item",
    "other",
    "unclear",
]

REQUIRED_FIELDS = [
    "name",
    "order_id",
    "product",
    "issue",
    "detail",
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


def normalize_order_id(order_id):
    if order_id is None:
        return None

    return order_id.strip().strip(".,!?;:")


def validate_output(data):
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: '{field}'.")

    if "issue" in data:
        if data["issue"] not in ISSUE_CATEGORIES:
            errors.append(
                f"Invalid issue '{data['issue']}'. "
                f"It is not in ISSUE_CATEGORIES."
            )

    return errors


def needs_human_review(data):
    reasons = []

    if data.get("issue") == "unclear":
        reasons.append(
            "The issue is unclear and requires human support."
        )

    if data.get("issue") == "other":
        reasons.append(
            "The issue is outside the predefined categories and requires human review."
        )

    if not data.get("order_id"):
        reasons.append(
            "The order ID is missing, so human support may be needed to identify the order."
        )

    return reasons


TEST_CASES = [
    {
        "name": "Clear delivery issue",
        "message": "Hi, my name is Ali. My order #5001 hasn't arrived. I ordered headphones.",
        "reason": "The customer provides the name, order ID, product, and a clear delivery problem.",
    },
    {
        "name": "Order ID with punctuation",
        "message": "Hi, my order #5002. I ordered a keyboard.",
        "reason": "The order ID contains sentence punctuation, so normalization should remove the period. The issue is not explained, so it should remain unclear.",
    },
    {
        "name": "Missing order ID",
        "message": "Hi, my name is Sara. I ordered a laptop.",
        "reason": "The name and product are available, but there is no order ID and no clear issue, so the missing order ID and unclear issue may require human support.",
    },
    {
        "name": "Invalid issue category",
        "message": "Hi, my name is Ahmed. My order #5004 has a shipping problem.",
        "reason": "This test deliberately uses an issue value that is not in ISSUE_CATEGORIES to confirm that validation can detect invalid structured output.",
    },
]


print("Structured Extraction Pipeline")
print("------------------------------")

for number, test in enumerate(TEST_CASES, start=1):
    print(f"\nTest {number}: {test['name']}")
    print("Customer message:", test["message"])

    extracted = extract_customer_data(test["message"])

    if test["name"] == "Invalid issue category":
       extracted["issue"] = "shipping_problem"
       extracted["detail"] = "Customer reports a shipping problem."

    print("Extracted data:", extracted)

    extracted["order_id"] = normalize_order_id(extracted["order_id"])

    print("Normalized data:", extracted)

    validation_errors = validate_output(extracted)

    if validation_errors:
        print("Validation: FAILED")
        for error in validation_errors:
            print("Reason:", error)
    else:
        print("Validation: PASSED")
        print("Reason: All required fields are present and the issue matches ISSUE_CATEGORIES.")

    if validation_errors:
        print("Human Review: REQUIRED")
        print("Reason: Validation failed, so the structured output cannot be safely processed automatically.")
    
        

        # print("Test Reason:", test["reason"])