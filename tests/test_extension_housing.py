import unittest
from decimal import Decimal as D
from models.extension_housing import extension_geometry,extension_budget,housing_metrics,housing_stress,money

class ExtensionHousingTests(unittest.TestCase):
    def test_geometry(self):
        q=extension_geometry()
        self.assertEqual(q["gross_floor"],D("20"))
        self.assertEqual(q["internal_floor"],D("16.28"))
        self.assertEqual(q["trench_excavation"],D("7.44"))
        self.assertEqual(q["foundation_concrete"],D("2.232"))
        self.assertEqual(q["net_wall"],D("27.90"))
        self.assertEqual(money(q["roof_gross"]),D("20.88"))
    def test_cost(self):
        x=extension_budget()
        self.assertEqual(len(x["items"]),19)
        self.assertEqual(x["direct"],D("33600.09"))
        self.assertEqual(x["inc_vat"],D("62092.97"))
        self.assertEqual(x["inc_vat"],x["ex_vat"]+x["vat"])
    def test_depth_and_cost_sensitivity(self):
        self.assertEqual(extension_budget("3")["inc_vat"],D("54090.76"))
        self.assertEqual(extension_budget(rate_change="-.10",risk_rate=".10")["inc_vat"],D("53648.32"))
        self.assertEqual(extension_budget(rate_change=".10",risk_rate=".25")["inc_vat"],D("73766.44"))
    def test_housing(self):
        x=housing_metrics()
        self.assertEqual(x["completion_award"],D("2675658"))
        self.assertEqual(x["scheme_per_home"],D("425253.65"))
        self.assertEqual(x["comparison_pretender"],D("475658"))
        self.assertEqual(money(x["pretender_change_pct"]),D("21.62"))
    def test_bond_stress(self):
        self.assertEqual(housing_stress("0","1300000")["net"],D("15710146"))
        self.assertEqual(housing_stress(".05","650000")["net"],D("16493928.90"))
        self.assertEqual(housing_stress(".10","0")["gross"],D("17277711.80"))
    def test_bad_input(self):
        for d in ("0","NaN"):
            with self.assertRaises(ValueError):
                extension_geometry(d)
        with self.assertRaises(ValueError):
            extension_budget(rate_change="-1")
        with self.assertRaises(ValueError):
            housing_stress("0","1300001")
