FIELD_DESCRIPTIONS = {
    "name": "The customer's name. Use null if the customer's name is not provided.",
    
    "order_id": "The customer's order number. Return only the order number without surrounding punctuation. Use null if no order number is provided.",
    
    "product": "The product mentioned by the customer. Use null if no product is identified.",
    
    "issue": "The customer's issue category. Use delivery, damaged, wrong_item, other, or unclear.",
    
    "detail": "Additional detail about the issue. Use null when there is no specific detail or when the issue is unclear.",
}

print("Field Descriptions")
print("------------------")

for field, description in FIELD_DESCRIPTIONS.items():
    print(f"{field}: {description}")