import unittest
from decimal import Decimal as D
from models.foundations import strip_foundation
class FoundationTests(unittest.TestCase):
    def test_quantities(self):
        r=strip_foundation(20,.6,1,.6,.3)
        self.assertEqual(r["excavation_m3"],D("12"))
        self.assertEqual(r["concrete_m3"],D("3.6"))
        self.assertEqual(r["remaining_void_m3"],D("8.4"))
    def test_invalid(self):
        with self.assertRaises(ValueError): strip_foundation(20,.6,1,.8,.3)
