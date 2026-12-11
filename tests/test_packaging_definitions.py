import unittest
from scripts.packaging_definitions import DEFINITIONS
from drynio_calc.definitions import calculate

class PackagingTests(unittest.TestCase):
    def test_board_weight_area(self):
        data = DEFINITIONS["board_weight_area"]
        values = {f["id"]: f["default"] for f in data["fields"]}
        expected = [.96,1.0004,.48,.5002,1020,960,1020.408,480,510.204]
        for (_,actual),target in zip(calculate(data,values),expected,strict=True):
            self.assertAlmostEqual(actual,target)
        values["extra"] = 0
        self.assertAlmostEqual(dict(calculate(data,values))["Total gross weight (kg)"],500.2)
        values["quantity"] = 1.5
        with self.assertRaises(ValueError):
            calculate(data,values)
