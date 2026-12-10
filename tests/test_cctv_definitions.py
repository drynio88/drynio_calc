import json
import unittest
from scripts.cctv_definitions import DEFINITIONS
from drynio_calc.definitions import parse, calculate
from drynio_calc.cctv import storage, poe, bandwidth, dori

class CCTVDefinitionTests(unittest.TestCase):
    def test_reference_values(self):
        for mid, fn in (("cctv_storage",storage),("poe",poe),("bandwidth",bandwidth),("dori",dori)):
            data = parse(json.dumps(DEFINITIONS[mid]).encode())
            values = {f["id"]:f["default"] for f in data["fields"]}
            expected = fn(*values.values())
            if mid == "dori":
                expected = (expected[0], *expected[1])
            actual = calculate(data,values)
            self.assertEqual(len(actual),len(expected))
            for (_,value), reference in zip(actual,expected):
                self.assertAlmostEqual(value,reference)
