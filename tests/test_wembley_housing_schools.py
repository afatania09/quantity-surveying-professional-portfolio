import unittest
from decimal import Decimal as D
from models.wembley_housing_schools import AREA, housing, elsley, send_school


class HousingSchoolsTests(unittest.TestCase):
    def test_housing_reconcile(self):
        x = housing()
        self.assertEqual(x["direct"], sum(x["elements"].values()) + x["demolition"] + x["remediation"])
        self.assertEqual(x["ex_vat"], x["works"] + x["fees"] + x["reserve"])
        self.assertEqual(x["historic_cil_sensitivity"] - x["ex_vat"], D("276731.58"))
        self.assertEqual(AREA, D("777.46"))

    def test_housing_stress(self):
        self.assertLess(housing(".9", "0", ".10")["ex_vat"], housing()["ex_vat"])
        self.assertGreater(housing("1.15", "200000", ".20")["ex_vat"], housing()["ex_vat"])

    def test_housing_invalid(self):
        for args in [("0", "0", "0"), ("NaN", "0", "0"), ("1", "-1", ".1"), ("1", "1", "1.1")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                housing(*args)

    def test_elsley_tender_and_area(self):
        x = elsley()
        self.assertEqual(x["tender_total"], D("7399410.84"))
        self.assertEqual(x["net_area_gain"], D("1909.3"))
        self.assertEqual(x["resulting_area"], D("4206.6"))
        self.assertEqual(x["executed_contract"], D("7204089.00"))

    def test_elsley_security_scenario(self):
        self.assertEqual(elsley()["hypothetical_uncovered"], D("50000"))
        self.assertEqual(elsley("50000", "100000")["hypothetical_uncovered"], D(0))
        with self.assertRaises(ValueError):
            elsley("-1")

    def test_send_variation(self):
        x = send_school()
        self.assertEqual(x["initial_award"], D("16258982.95"))
        self.assertEqual(x["variation_bridge"], x["approved_2026_combined"])
        self.assertEqual(x["approved_2026_combined"], D("22204085.34"))
        self.assertEqual(x["unlike_scope_gap"], D("-84173.62"))

    def test_send_scope_and_change(self):
        x = send_school()
        self.assertEqual(x["stage2_less_initial_main"], D("7408099.98"))
        self.assertEqual(x["stage2_less_initial_combined"], D("5752686.90"))
        self.assertEqual(x["combined_increase"], D("5945102.39"))


if __name__ == "__main__":
    unittest.main()
