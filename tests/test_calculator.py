import unittest
from services.calculator import calculate_order_total
from services.exporter import generate_revenue_report

class TestOrderService(unittest.TestCase):
    def test_discount_and_vat_order(self):
        order = {"status": "completed", "items": [{"price": 3000, "qty": 2}]}
        self.assertEqual(calculate_order_total(order), 6480.0)

    def test_no_discount_under_5000(self):
        order = {"status": "completed", "items": [{"price": 5000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order), 6000.0)

    def test_negative_price_raises_error(self):
        order = {"status": "completed", "items": [{"price": -500, "qty": 1}]}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_empty_order_raises_error(self):
        order = {"status": "completed", "items": []}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_canceled_and_empty_orders_ignored_in_report(self):
        orders = [
            {"status": "canceled", "items": [{"price": 10000, "qty": 1}]},
            {"status": "completed", "items": []},
            {"status": "completed", "items": [{"price": -100, "qty": 1}]}
        ]
        report = generate_revenue_report(orders)
        self.assertEqual(report["orders_processed"], 0)
        self.assertEqual(report["total_revenue"], 0.0)
        self.assertEqual(report["average_check"], 0.0)

if __name__ == "__main__":
    unittest.main()
