import unittest
from decimal import Decimal as D
from models.portfolio_cases import bathroom_quantities,bathroom_cost,money,qr3_metrics

class PortfolioCases(unittest.TestCase):
    def test_takeoff(self):
        q=bathroom_quantities()
        self.assertEqual(q["floor_m2"],D("4.8"))
        self.assertEqual(q["wall_m2"],D("19.04"))
        self.assertEqual(q["wall_tile_packs"],D(21))
    def test_budget(self):
        r=bathroom_cost()
        self.assertEqual(r["direct"],D("4441.50"))
        self.assertEqual(r["contract"],D("5198.48"))
        self.assertEqual(money(r["including_vat"]),D("7173.90"))
    def test_sensitivity(self):
        self.assertEqual(money(bathroom_cost(labour_change="-.15",risk_rate=".10")["including_vat"]),D("6280.10"))
        self.assertEqual(money(bathroom_cost(labour_change=".15",risk_rate=".25")["including_vat"]),D("8458.97"))
    def test_qr3(self):
        r=qr3_metrics()
        self.assertEqual(r["increase"],D("626930"))
        self.assertEqual(r["award_inc_vat"],D("1712316"))
        self.assertEqual(money(r["increase_pct"]),D("78.37"))
        self.assertEqual(money(r["gross_savings_ratio_years"]),D("2.64"))
