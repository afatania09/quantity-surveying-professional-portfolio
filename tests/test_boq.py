import unittest
from decimal import Decimal
from models.boq import extend
class BoqTests(unittest.TestCase):
    def test_extension(self):
        self.assertEqual(extend([dict(id="A",quantity="22.6",rate="151.455")])[0]["amount"],Decimal("3422.88"))
    def test_duplicate(self):
        row=dict(id="A",quantity=1,rate=2)
        with self.assertRaises(ValueError): extend([row,row])
    def test_negative(self):
        with self.assertRaises(ValueError): extend([dict(id="A",quantity=-1,rate=2)])
