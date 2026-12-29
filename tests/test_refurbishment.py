import unittest
from decimal import Decimal as D
from models.refurbishment import estimate, auction_cash, roof_area

class RefurbishmentTests(unittest.TestCase):
    def test_damp_direct(self):
        self.assertEqual(estimate("damp","investigate")["direct"], D("1500"))
        self.assertEqual(estimate("damp","investigate")["contract"], D("0"))
    def test_damp_scopes(self):
        a,b,c = [estimate("damp",s) for s in ("investigate","targeted","extended")]
        self.assertLess(a["inc_vat"],b["inc_vat"])
        self.assertLess(b["inc_vat"],c["inc_vat"])
        self.assertNotIn("D07", {x["id"] for x in c["items"]})
        self.assertIn("D12", {x["id"] for x in c["items"]})
    def test_industrial_scope_exclusion(self):
        a,b,c = [estimate("industrial",s) for s in ("repair","renew","adverse")]
        self.assertLess(a["inc_vat"],b["inc_vat"])
        self.assertLess(b["inc_vat"],c["inc_vat"])
        ids = {x["id"] for x in c["items"]}
        self.assertNotIn("W05",ids)
        self.assertNotIn("W04",ids)
        self.assertIn("W07",ids)
    def test_reconciliation(self):
        x=estimate("industrial","renew",risk_rate="0")
        self.assertEqual(x["ex_vat"],x["contract"]+x["professional_fees"])
        self.assertEqual(x["inc_vat"],x["ex_vat"]+x["vat"])
        self.assertEqual(x["contract"], x["works_direct"]+x["preliminaries"]+x["overhead_profit"])
    def test_input_rejection(self):
        for kw in ({"rate_factor":"0"},{"rate_factor":"NaN"},{"risk_rate":"-1"},{"risk_rate":"1.1"}):
            with self.assertRaises(ValueError): estimate("damp","targeted",**kw)
        with self.assertRaises(ValueError): estimate("damp","unknown")
    def test_auction_minimum(self):
        self.assertEqual(auction_cash("0")["subtotal"],D("197340"))
        self.assertEqual(auction_cash("0","500000")["admin"], D("1500"))
    def test_roof_geometry(self):
        self.assertEqual(roof_area("30","20","0"),D("600"))
        self.assertAlmostEqual(float(roof_area()),609.12,places=2)
    def test_rate_stress_increases_cost(self):
        self.assertGreater(estimate("industrial","renew","1.10")["inc_vat"],estimate("industrial","renew")["inc_vat"])

if __name__ == "__main__":
    unittest.main()
