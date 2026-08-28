ISSUE_CATEGORIES = [
    "delivery",
    "damaged",
    "wrong_item",
    "other",
    "unclear",
]


valid_output = {
    "name": "Ali",
    "order_id": "1001",
    "product": "wireless headphones",
    "issue": "delivery",
    "detail": "Order hasn't arrived",
}


invalid_output = {
    "name": "Ali",
    "order_id": "1001",
    "product": "wireless headphones",
    "issue": "shipping_problem",
    "detail": "Order hasn't arrived",
}


print("Valid vs Invalid Structured Output")
print("----------------------------------")

print("\nValid output:")
print(valid_output)

valid_issue = valid_output["issue"]

print("\nIs issue valid?")
print(valid_issue in ISSUE_CATEGORIES)

if valid_issue in ISSUE_CATEGORIES:
    print(f"Reason: '{valid_issue}' matches one of the allowed ISSUE_CATEGORIES.")
else:
    print(f"Reason: '{valid_issue}' is not in ISSUE_CATEGORIES.")


print("\nInvalid output:")
print(invalid_output)

invalid_issue = invalid_output["issue"]

print("\nIs issue valid?")
print(invalid_issue in ISSUE_CATEGORIES)

if invalid_issue in ISSUE_CATEGORIES:
    print(f"Reason: '{invalid_issue}' matches one of the allowed ISSUE_CATEGORIES.")
else:
    print(f"Reason: '{invalid_issue}' is not in ISSUE_CATEGORIES.")