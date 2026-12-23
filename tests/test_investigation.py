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