import unittest
from drynio_calc.cctv import storage, poe, bandwidth, dori

class CCTVTests(unittest.TestCase):
    def test_storage(self):
        daily, total, reserved = storage(6, 4, 14)
        self.assertAlmostEqual(daily, 259.2)
        self.assertAlmostEqual(total, 3.6288)
        self.assertAlmostEqual(reserved, 4.35456)
    def test_poe(self):
        self.assertEqual(poe(6, 8), (48, 60))
    def test_bandwidth(self):
        self.assertEqual(bandwidth(6, 4), (24, 30))
    def test_dori(self):
        density, widths = dori(2560, 10)
        self.assertEqual(density, 256)
        self.assertAlmostEqual(widths[-1], 10.24)
    def test_invalid(self):
        for args in [(0,4,14), (1.5,4,14), (6,float("nan"),14), (6,4,14,101)]:
            with self.assertRaises(ValueError):
                storage(*args)
