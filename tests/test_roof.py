import unittest
from models.roof import gable
class RoofTests(unittest.TestCase):
    def test_geometry(self):
        r=gable(8,6,35)
        self.assertAlmostEqual(r["covering"],48/0.8191520442889918)
        self.assertEqual(r["ridge"],8)
        self.assertEqual(r["eaves"],16)
    def test_invalid(self):
        with self.assertRaises(ValueError): gable(8,6,90)
