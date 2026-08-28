import unittest

from refined.order_processor import OrderProcessor


class TestOrderProcessor(unittest.TestCase):

    def test_normal_order(self):
        order = [
            {"name": "Keyboard", "price": 50, "quantity": 1},
        ]

        result = OrderProcessor.process_order(order)

        self.assertEqual(result, 50)

    def test_multiple_quantities(self):
        order = [
            {"name": "Mouse", "price": 25, "quantity": 2},
        ]

        result = OrderProcessor.process_order(order)

        self.assertEqual(result, 50)

    def test_multiple_items(self):
        order = [
            {"name": "Keyboard", "price": 50, "quantity": 1},
            {"name": "Mouse", "price": 25, "quantity": 2},
        ]

        result = OrderProcessor.process_order(order)

        self.assertEqual(result, 100)

    def test_empty_order(self):
        with self.assertRaises(ValueError):
            OrderProcessor.process_order([])

    def test_negative_price(self):
        order = [
            {"name": "Keyboard", "price": -10, "quantity": 1},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)

    def test_infinite_price(self):
        order = [
            {"name": "Keyboard", "price": float("inf"), "quantity": 1},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)

    def test_zero_quantity(self):
        order = [
            {"name": "Keyboard", "price": 50, "quantity": 0},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)

    def test_negative_quantity(self):
        order = [
            {"name": "Keyboard", "price": 50, "quantity": -1},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)

    def test_boolean_quantity(self):
        order = [
            {"name": "Keyboard", "price": 50, "quantity": True},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)

    def test_missing_required_field(self):
        order = [
            {"name": "Keyboard", "quantity": 1},
        ]

        with self.assertRaises(ValueError):
            OrderProcessor.process_order(order)


if __name__ == "__main__":
    unittest.main()