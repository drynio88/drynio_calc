import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from scripts.build_modules import build
from drynio_calc.repository import parse_catalog
from drynio_calc.installer import install, remove
from drynio_calc.definitions import load_installed, calculate
from drynio_calc.modules import discover

class PackageIntegrationTests(unittest.TestCase):
    def test_build_install_calculate_remove(self):
        with tempfile.TemporaryDirectory() as tmp:
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                build()
                packages = Path("dist/modules")
                root = Path(tmp)/"installed"
                entries = parse_catalog((packages/"catalog.json").read_bytes(), packages=True)
                self.assertEqual(len(entries),4)
                for module,digest in entries:
                    raw = (packages/(module.id+".zip")).read_bytes()
                    self.assertEqual(hashlib.sha256(raw).hexdigest(),digest)
                    install(root,module,digest,raw)
                    definition = load_installed(root,module.id)
                    self.assertIsNotNone(definition)
                    values = {f["id"]:f["default"] for f in definition["fields"]}
                    self.assertTrue(calculate(definition,values))
                    install(root,module,digest,raw)
                    self.assertEqual(discover(root),([module],[]))
                    remove(root,module.id)
                    self.assertEqual(discover(root),([],[]))
            finally:
                os.chdir(previous)
