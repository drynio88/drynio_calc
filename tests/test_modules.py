import json
import tempfile
import unittest
from pathlib import Path
from drynio_calc.modules import discover

class ModuleTests(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(discover(Path(tmp) / "missing"), ([], []))

    def test_valid_and_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            good = root / "poe"
            good.mkdir()
            (good / "manifest.json").write_text(json.dumps(dict(id="poe", name="PoE", version="1.0.0", category="CCTV", description="Power budget")))
            bad = root / "bad"
            bad.mkdir()
            (bad / "manifest.json").write_text("{}")
            modules, errors = discover(root)
            self.assertEqual([m.id for m in modules], ["poe"])
            self.assertEqual(len(errors), 1)
