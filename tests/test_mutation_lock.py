import tempfile
import unittest
from pathlib import Path
from drynio_calc.installer import mutation_lock, remove
from drynio_calc.modules import discover

class MutationLockTests(unittest.TestCase):
    def test_contention(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with mutation_lock(root):
                with self.assertRaises(ValueError):
                    remove(root,"poe")
                self.assertEqual(discover(root),([],[]))
            self.assertFalse((root/".mutation-lock").exists())

    def test_release_after_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(RuntimeError):
                with mutation_lock(root):
                    raise RuntimeError("failure")
            with mutation_lock(root):
                self.assertTrue((root/".mutation-lock").is_dir())
