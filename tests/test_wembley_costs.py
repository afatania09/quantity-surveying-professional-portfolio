import unittest
from decimal import Decimal as D
from models.wembley_costs import estimate,bridgewater_delta,barham_budget
class WembleyTests(unittest.TestCase):
    def test_conversion_scope(self):
        x=estimate("C16","conversion")
        self.assertEqual(x["works"],D("161875.00"))
        self.assertEqual(x["fees"],D("6500.00"))
    def test_newbuild_reconcile(self):
        x=estimate("C17","newbuild")
        self.assertEqual(x["ex_vat"],x["contract"]+x["fees"]+x["reserve"])
        self.assertEqual(x["contract"],x["works"]+x["prelim"]+x["ohp"])
    def test_windows(self):
        self.assertLess(estimate("C28","repair")["ex_vat"],estimate("C28","replace")["ex_vat"])
    def test_rates_and_risk(self):
        self.assertGreater(estimate("C17","newbuild","1.15",".25")["ex_vat"],estimate("C17","newbuild")["ex_vat"])
        for args in [("0",".15"),("NaN",".15"),("1","1.1")]:
            with self.assertRaises(ValueError): estimate("C17","newbuild",*args)
        with self.assertRaises(ValueError): estimate("wrong","newbuild")
    def test_bridgewater(self):
        x=bridgewater_delta()
        self.assertEqual(x["homes_delta"],49)
        self.assertEqual(x["industrial_gia_delta"],350)
        self.assertEqual(x["total_direct"],x["res_direct"]+x["industrial_direct"])
        with self.assertRaises(ValueError): bridgewater_delta(efficiency="0")
    def test_barham(self):
        x=barham_budget()
        self.assertEqual(x["arithmetic_check"],x["published"])
        self.assertEqual(x["remaining_restricted_funds"],D("17757"))
        self.assertEqual(x["vat_rounding_difference"],D(".60"))
        self.assertLess(barham_budget(".10")["remaining_restricted_funds"],0)
if __name__=="__main__":
    unittest.main()
