import unittest
from decimal import Decimal as D
from models.estimate import estimate
class EstimateTests(unittest.TestCase):
    def test_direct(self):
        r=estimate([{"quantity":"2","rate":"50"}],D(0),D(0),D(0),D(0))
        self.assertEqual(r["total"],D(100))
    def test_wicken_scenario(self):
        rows=[{"quantity":str(q),"rate":str(r)} for q,r in [(1,2500),(3,600),(1,350),(20,150)]]
        result=estimate(rows)
        self.assertEqual(result["direct"],D(7650))
        self.assertEqual(result["total"],D("13366.08"))
if __name__=="__main__":
    unittest.main()
