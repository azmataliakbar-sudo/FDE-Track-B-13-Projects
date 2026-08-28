def process_order(items):
    total = sum(item["price"] * item["quantity"] for item in items)
    return total


if __name__ == "__main__":
    order = [
        {"name": "Keyboard", "price": 50, "quantity": 1},
        {"name": "Mouse", "price": 25, "quantity": 2},
    ]

    total = process_order(order)

    print(f"Order total: ${total:.2f}")