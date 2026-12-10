import json
import unittest
from unittest.mock import patch, MagicMock
from drynio_calc.repository import parse_catalog, fetch_catalog, CATALOG_URL, MAX_BYTES

class CatalogTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(parse_catalog(b'{"schema":1,"modules":[]}'), [])
    def test_valid(self):
        entry = dict(id="poe", name="PoE", version="1.0.0", category="CCTV", description="Power")
        self.assertEqual(parse_catalog(json.dumps(dict(schema=1, modules=[entry])).encode())[0].id, "poe")
        with self.assertRaises(ValueError):
            parse_catalog(json.dumps(dict(schema=1, modules=[entry, entry])).encode())
    def test_invalid(self):
        for raw in [b'[]', b'{"schema":2,"modules":[]}', b'{"schema":1,"modules":[{}]}', b'x'*(MAX_BYTES+1)]:
            with self.assertRaises(ValueError):
                parse_catalog(raw)
    @patch("drynio_calc.repository.urlopen")
    def test_fetch(self, opener):
        response = MagicMock()
        response.geturl.return_value = CATALOG_URL
        response.read.return_value = b'{"schema":1,"modules":[]}'
        opener.return_value.__enter__.return_value = response
        self.assertEqual(fetch_catalog(), [])
        opener.assert_called_once_with(CATALOG_URL, timeout=10)
        response.geturl.return_value = "https://example.com/"
        with self.assertRaises(ValueError):
            fetch_catalog()
