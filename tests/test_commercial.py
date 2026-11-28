import unittest
from decimal import Decimal as D
from models.commercial import cashflow,final_account,payment
class CommercialTests(unittest.TestCase):
    def test_cashflow(self):
        self.assertEqual(sum(cashflow(420000,[5,15,25,25,20,10])),D(420000))
    def test_account(self):
        self.assertEqual(final_account(400000,[18000,7000],5000),D(420000))
    def test_payment(self):
        self.assertEqual(payment(180000,.05,110000),D(61000))
