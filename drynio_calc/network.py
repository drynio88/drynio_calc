"""HTTPS trust for source and frozen desktop builds."""
import ssl
import sys
from pathlib import Path
from urllib.request import urlopen as _urlopen

def tls_context():
    context = ssl.create_default_context()
    if sys.platform.startswith("linux"):
        for path in ("/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt", "/etc/ssl/cert.pem"):
            if Path(path).is_file():
                context.load_verify_locations(cafile=path)
                break
    if getattr(sys, "frozen", False):
        import certifi
        context.load_verify_locations(cafile=certifi.where())
    return context

def urlopen(url, *, timeout):
    return _urlopen(url, timeout=timeout, context=tls_context())
