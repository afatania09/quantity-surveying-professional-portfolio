import unittest
from decimal import Decimal as D
from models.wembley_complex_development import aparthotel, student, olympic


class ComplexDevelopmentTests(unittest.TestCase):
    def test_budget_reconciles(self):
        for fun in (aparthotel, student, olympic):
            x = fun()
            self.assertEqual(x["direct"], sum(x["lines"].values()))
            self.assertEqual(x["works"], x["direct"]+x["prelim"]+x["ohp"])
            self.assertEqual(x["total_ex_vat"], x["works"]+x["fees"]+x["reserve"])

    def test_elm_report_inputs(self):
        x = aparthotel()
        self.assertEqual(x["rooms"], 318)
        self.assertEqual(x["room_gain"], 92)
        self.assertEqual(x["community_gain_sqm"],75)
        self.assertEqual(x["room_area_proxy"],D("5515.0"))
        self.assertEqual(x["conditional_carbon_estimates_arithmetic_only"],D("119842.50"))

    def test_student_mix_and_contributions(self):
        x = student()
        self.assertEqual(x["beds"],639)
        self.assertEqual(x["accessible_share_pct"],D("10.02"))
        self.assertEqual(x["kitchen_area"],D("1863"))
        self.assertEqual(x["proposed_fixed_contributions"],D("4127000"))

    def test_olympic_area_and_cashflow(self):
        x = olympic()
        self.assertEqual(x["added_gia"],D("29893"))
        self.assertEqual(x["net_gia_gain"],D("26333"))
        self.assertEqual(x["total_gia"],D("42422"))
        self.assertEqual(sum(x["illustrative_works_cashflow"]),x["works"])
        self.assertEqual(x["proposed_fixed_contributions"],D("1083730"))

    def test_sensitivity(self):
        for fun in (aparthotel, student, olympic):
            self.assertLess(fun(factor=".9",risk=".10")["total_ex_vat"],fun()["total_ex_vat"])
            self.assertGreater(fun(factor="1.15",risk=".20")["total_ex_vat"],fun()["total_ex_vat"])
        self.assertGreater(aparthotel(".55")["total_ex_vat"],aparthotel()["total_ex_vat"])
        self.assertGreater(student(".65")["total_ex_vat"],student()["total_ex_vat"])

    def test_invalid_assumption(self):
        for bad in ("0", "-1","NaN","Infinity","1.1"):
            for fun in (aparthotel,student):
                with self.assertRaises(ValueError):
                    fun(bad)
            with self.assertRaises(ValueError):
                olympic(risk=bad)
