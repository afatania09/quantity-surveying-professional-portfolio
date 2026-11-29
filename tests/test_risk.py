import unittest
from models.risk import simulate
class RiskTests(unittest.TestCase):
    def test_no_risk(self):
        self.assertEqual(simulate(100,[],10)["P80"],100)
    def test_certain_risk(self):
        self.assertEqual(simulate(100,[(1,20,20,20)],10)["P80"],120)
