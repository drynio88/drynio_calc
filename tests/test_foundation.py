import unittest
from drynio_calc import __version__
from drynio_calc.app import PAGES

class FoundationTests(unittest.TestCase):
    def test_version(self):
        self.assertEqual(__version__, "0.0.5")

    def test_navigation(self):
        self.assertEqual(set(PAGES), {"Pulpit", "Moje kalkulatory", "Repozytorium", "Ustawienia"})
