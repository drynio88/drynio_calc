import unittest
from scripts.engineering_definitions import DEFINITIONS
from drynio_calc.definitions import calculate

class EngineeringTests(unittest.TestCase):
    def test_reference_values(self):
        expected = {"file_transfer":[80000/90,80000/90/60,80000/90/3600],"energy_cost":[82.8,91.08],"ups_runtime":[216*.6*.85/115,216*.6*.85/115*60],"ohms_law":[2,24]}
        for key, definition in DEFINITIONS.items():
            with self.subTest(key=key):
                values = {f["id"]:f["default"] for f in definition["fields"]}
                for (_,actual), target in zip(calculate(definition,values),expected[key],strict=True):
                    self.assertAlmostEqual(actual,target)
