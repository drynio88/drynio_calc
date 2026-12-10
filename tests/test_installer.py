import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from dataclasses import asdict
from drynio_calc.modules import Module, discover
from drynio_calc.installer import install, remove

class InstallerTests(unittest.TestCase):
    def test_install_update_remove(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for version in ("1.0.0", "1.1.0"):
                module = Module("poe", "PoE", version, "CCTV", "Power")
                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w") as z:
                    z.writestr("manifest.json", json.dumps(asdict(module)))
                raw = buf.getvalue()
                with self.assertRaises(ValueError):
                    install(root, module, "0"*64, raw)
                install(root, module, hashlib.sha256(raw).hexdigest(), raw)
                self.assertEqual(discover(root), ([module], []))
            remove(root, "poe")
            self.assertEqual(discover(root), ([], []))
    def test_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as z:
                z.writestr("../escape", "bad")
            raw = buf.getvalue()
            with self.assertRaises(ValueError):
                install(Path(tmp), Module("poe","PoE","1.0.0","CCTV","Power"), hashlib.sha256(raw).hexdigest(), raw)
            with self.assertRaises(ValueError):
                remove(Path(tmp), "../escape")
    def test_backup_id_and_executable_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for version in ("1.0.0", "1.1.0"):
                module = Module("backup", "Backup", version, "IT", "Test")
                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w") as z:
                    z.writestr("manifest.json", json.dumps(asdict(module)))
                raw = buf.getvalue()
                install(root, module, hashlib.sha256(raw).hexdigest(), raw)
                self.assertEqual(discover(root), ([module], []))
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w") as z:
                z.writestr("manifest.json", json.dumps(asdict(module)))
                z.writestr("calculator.py", "raise RuntimeError()")
            raw = buf.getvalue()
            with self.assertRaises(ValueError):
                install(root, module, hashlib.sha256(raw).hexdigest(), raw)
            self.assertEqual(discover(root), ([module], []))
