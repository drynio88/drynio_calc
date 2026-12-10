import tempfile
import unittest
from pathlib import Path
from drynio_calc.installer import mutation_lock, remove, recover
from drynio_calc.modules import discover

class MutationLockTests(unittest.TestCase):
    def test_contention(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with mutation_lock(root):
                with self.assertRaises(ValueError):
                    remove(root,"poe")
                self.assertEqual(discover(root),([],[]))
            self.assertTrue((root/".mutation-lock").is_file())

    def test_release_after_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(RuntimeError):
                with mutation_lock(root):
                    raise RuntimeError("failure")
            with mutation_lock(root):
                self.assertTrue((root/".mutation-lock").is_file())

    def test_restore_missing_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            backup = root/".recovery-poe"
            backup.mkdir()
            (backup/"marker").write_text("old")
            (root/".stage-abandoned").mkdir()
            recover(root)
            self.assertEqual((root/"poe"/"marker").read_text(),"old")
            self.assertFalse(backup.exists())
            self.assertFalse((root/".stage-abandoned").exists())
