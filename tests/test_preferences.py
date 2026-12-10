import tempfile
import unittest
from pathlib import Path
from drynio_calc.preferences import load_theme, save_theme

class PreferenceTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"settings"/"preferences.json"
            self.assertEqual(load_theme(path), "system")
            for theme in ("dark", "light", "system"):
                save_theme(path, theme)
                self.assertEqual(load_theme(path), theme)
            with self.assertRaises(ValueError):
                save_theme(path, "invalid")
            path.write_text("{bad")
            self.assertEqual(load_theme(path), "system")
