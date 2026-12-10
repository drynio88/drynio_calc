import ssl
import unittest
from unittest.mock import patch
from drynio_calc.network import tls_context, urlopen

class NetworkTests(unittest.TestCase):
    def test_verified_context(self):
        context = tls_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    @patch("drynio_calc.network._urlopen")
    def test_request_uses_context(self, request):
        urlopen("https://github.com", timeout=10)
        context = request.call_args.kwargs["context"]
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
