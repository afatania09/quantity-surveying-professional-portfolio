import unittest
from decimal import Decimal as D
from models.wembley_brownfield_heritage import BLOCKS, fifth_way, soil_premium, town_hall_accounts, window_package


class BrownfieldHeritageTests(unittest.TestCase):
    def test_room_and_parcel_mix(self):
        self.assertEqual(sum(v[0] for v in BLOCKS.values()),192)
        self.assertEqual(sum(v[1] for v in BLOCKS.values()),567)
        x=fifth_way()
        self.assertEqual(x["north_beds"]+x["south_beds"],759)
        self.assertEqual(x["minimum_50pct"],380)
        self.assertEqual(x["identified_contributions"],D(365250))

    def test_soil_scenario(self):
        x=soil_premium()
        self.assertEqual(x["volume"],D(900))
        self.assertEqual(x["tonnes"],D(1620))
        self.assertEqual(x["premium"],D(291600))
        self.assertEqual(soil_premium("0")["premium"],D(0))

    def test_budget_reconciles(self):
        x=fifth_way()
        self.assertEqual(x["direct"],sum(x["lines"].values()))
        self.assertEqual(x["works"],x["direct"]+x["prelim"]+x["ohp"])
        self.assertEqual(x["total_ex_vat"],x["works"]+x["fees"]+x["reserve"])
        self.assertEqual(x["north_pbsa_direct"]+x["south_pbsa_direct"],sum(x["lines"][b] for b in BLOCKS))

    def test_sensitivity(self):
        self.assertGreater(fifth_way(affected_share=".4")["total_ex_vat"],fifth_way()["total_ex_vat"])
        self.assertGreater(fifth_way(efficiency=".65")["total_ex_vat"],fifth_way()["total_ex_vat"])

    def test_invalid(self):
        for x in ("NaN","Infinity","-1","1.01"):
            with self.assertRaises(ValueError):
                soil_premium(x)
        for x in ("0","NaN","-1","1.01"):
            with self.assertRaises(ValueError):
                fifth_way(efficiency=x)
        with self.assertRaises(ValueError):
            window_package("2.5")

    def test_account_bridge(self):
        x=town_hall_accounts()
        self.assertEqual(x["asset_2014"],D(27316000))
        self.assertEqual(x["reclassification_2015"],D(40712000))
        self.assertEqual(x["investment_2015"],D(44059000))
        self.assertEqual(x["final_area"],D(12580))
        self.assertEqual(x["net_gain"],D(2517))
        self.assertEqual(x["existing"],x["retained"]+x["demolish"])

    def test_window_package(self):
        x=window_package()
        self.assertEqual(x["repair_with_reserve"],D(122400))
        self.assertEqual(x["replace_with_reserve"],D(208800))
        self.assertEqual(x["arithmetic_difference"],D(86400))
