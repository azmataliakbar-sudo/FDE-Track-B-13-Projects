import math


class OrderProcessor:
    @staticmethod
    def process_order(items):
        if not items:
            raise ValueError("Order must contain at least one item.")

        total = 0.0

        for index, item in enumerate(items, start=1):
            if "name" not in item:
                raise ValueError(
                    f"Item {index}: missing required field 'name'."
                )

            if not isinstance(item["name"], str) or not item["name"].strip():
                raise ValueError(
                    f"Item {index}: name must be a non-empty string."
                )

            if "price" not in item:
                raise ValueError(
                    f"Item {index}: missing required field 'price'."
                )

            if not isinstance(item["price"], (int, float)):
                raise ValueError(
                    f"Item {index}: price must be a number."
                )

            if not math.isfinite(item["price"]):
                raise ValueError(
                    f"Item {index}: price must be finite."
                )

            if item["price"] <= 0:
                raise ValueError(
                    f"Item {index}: price must be positive."
                )

            if "quantity" not in item:
                raise ValueError(
                    f"Item {index}: missing required field 'quantity'."
                )

            if isinstance(item["quantity"], bool) or not isinstance(item["quantity"], int):
                raise ValueError(
                    f"Item {index}: quantity must be an integer."
                )

            if item["quantity"] <= 0:
                raise ValueError(
                    f"Item {index}: quantity must be positive."
                )

            total += item["price"] * item["quantity"]

        return total


if __name__ == "__main__":
    order = [
        {"name": "Keyboard", "price": 50, "quantity": 1},
        {"name": "Mouse", "price": 25, "quantity": 2},
    ]

    total = OrderProcessor.process_order(order)

    print(f"Order total: ${total:.2f}")