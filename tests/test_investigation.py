import unittest
from routeflow.app import Application


class InvestigationTests(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_rf01_same_zone_and_weight_different_service(self):
        standard_price = self.app.quotes.quote("north", 2, "standard")
        express_price = self.app.quotes.quote("north", 2, "express")
        self.assertEqual(standard_price, 200)
        self.assertEqual(express_price, 400)

    def test_rf01_reverse_order_collision(self):
        express_price = self.app.quotes.quote("south", 2, "express")
        standard_price = self.app.quotes.quote("south", 2, "standard")
        self.assertEqual(express_price, 320)
        self.assertEqual(standard_price, 160)

    def test_quote_cache_hit_and_refresh(self):
        first = self.app.quotes.quote("north", 2, "standard")
        self.app.tariffs.update("north", 150)
        cached = self.app.quotes.quote("north", 2, "standard")
        self.assertEqual(cached, first)

        self.app.quotes.refresh()
        recalculated = self.app.quotes.quote("north", 2, "standard")
        self.assertEqual(recalculated, 300)

    def test_invalid_weight_raises(self):
        for bad_weight in (0, -1, -10):
            with self.subTest(weight=bad_weight):
                with self.assertRaises(ValueError):
                    self.app.bookings.confirm("north", bad_weight, "standard")

    def test_invalid_service_raises(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", 1, "vip")

    def test_boundary_weight_and_regular_lane(self):
        order = self.app.bookings.confirm("south", 1, "standard")
        self.assertEqual(order["amount"], 80)
        booking = self.app.store.get(order["number"])
        self.assertEqual(self.app.dispatch.lane(booking), "regular")

    def test_receipt_matches_confirmed_amount_before_tariff_change(self):
        order = self.app.bookings.confirm("north", 2, "standard")
        receipt = self.app.receipts.receipt(order["number"])
        self.assertEqual(receipt["amount"], order["amount"])

    def test_receipt_amount_fixed_after_tariff_change(self):
        order = self.app.bookings.confirm("north", 2, "standard")
        self.assertEqual(order["amount"], 200)

        self.app.tariffs.update("north", 150)
        self.app.quotes.refresh()

        receipt = self.app.receipts.receipt(order["number"])
        self.assertEqual(receipt["amount"], 200)

        new_order = self.app.bookings.confirm("north", 2, "standard")
        self.assertEqual(new_order["amount"], 300)