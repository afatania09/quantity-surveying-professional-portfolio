import unittest
from decimal import Decimal as D
from models.rate_build_up import unit_rate,rebase
from models.measurement import net_wall
class Rates(unittest.TestCase):
    def test_wall(self):
        self.assertEqual(net_wall(10,2.5,[(2,1.2)]),D("22.6"))
    def test_rate(self):
        rows=[dict(quantity=q,price=p,waste=w) for q,p,w in [(60,.9,.05),(1,8,0),(1.5,32,0),(.75,20,0),(1,4,0)]]
        self.assertEqual(unit_rate(rows)["rate"],D("151.4550"))
    def test_index(self):
        self.assertEqual(rebase(100,100,120),D(120))
