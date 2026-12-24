import unittest
from datetime import datetime, timezone

from delivery import delivery_time


def utc(y, m, d, h, mi):
    return datetime(y, m, d, h, mi, tzinfo=timezone.utc)


class DeliveryTimeTests(unittest.TestCase):
    def test_morning_order(self):
        self.assertEqual(delivery_time(utc(2026, 1, 15, 9, 30)), "10:30")

    def test_afternoon_order_in_winter(self):
        # 14:00 UTC in December is 14:00 in London (GMT). Lunch at 15:00.
        self.assertEqual(delivery_time(utc(2026, 12, 3, 14, 0)), "15:00")

    def test_afternoon_order_in_summer(self):
        # 13:00 UTC in July is 14:00 in London (BST). Lunch at 15:00.
        self.assertEqual(delivery_time(utc(2026, 7, 9, 13, 0)), "15:00")


if __name__ == "__main__":
    unittest.main()
