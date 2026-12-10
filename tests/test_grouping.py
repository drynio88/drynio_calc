import unittest
from drynio_calc.modules import Module
from drynio_calc.grouping import group_entries

class GroupingTests(unittest.TestCase):
    def test_dynamic_categories(self):
        a = (Module("poe","PoE","1.0.0","CCTV","Power"), None)
        b = (Module("ups","UPS","1.0.0","Energetyka","Battery"), None)
        self.assertEqual(group_entries([b,a]), [("CCTV",[a]),("Energetyka",[b])])
        self.assertEqual(group_entries([a,b],"battery"), [("Energetyka",[b])])
        self.assertEqual(group_entries([a,b],"POE"), [("CCTV",[a])])
        self.assertEqual(group_entries([a,b],"missing"), [])
