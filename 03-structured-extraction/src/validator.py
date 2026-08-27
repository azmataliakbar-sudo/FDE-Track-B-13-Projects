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


def validate_output(data):
    errors = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: '{field}'.")

    # Check issue category
    if "issue" in data:
        if data["issue"] not in ISSUE_CATEGORIES:
            errors.append(
                f"Invalid issue '{data['issue']}'. "
                f"It is not in ISSUE_CATEGORIES."
            )

    return errors


valid_output = {
    "name": "Ali",
    "order_id": "1001",
    "product": "wireless headphones",
    "issue": "delivery",
    "detail": "Order hasn't arrived",
}


invalid_output = {
    "name": "Ali",
    "order_id": "1002",
    "product": "laptop",
    "issue": "shipping_problem",
    "detail": "Package problem",
}


print("Structured Output Validation")
print("----------------------------")

print("\nValid Output:")
print(valid_output)

valid_errors = validate_output(valid_output)

if not valid_errors:
    print("Validation: PASSED")
    print("Reason: All required fields are present and the issue matches ISSUE_CATEGORIES.")
else:
    print("Validation: FAILED")
    for error in valid_errors:
        print("Reason:", error)


print("\nInvalid Output:")
print(invalid_output)

invalid_errors = validate_output(invalid_output)

if not invalid_errors:
    print("Validation: PASSED")
    print("Reason: All validation checks passed.")
else:
    print("Validation: FAILED")
    for error in invalid_errors:
        print("Reason:", error)