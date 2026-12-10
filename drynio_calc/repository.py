"""Read-only catalog from the official repository."""
import json
import re
from urllib.request import urlopen
from urllib.error import HTTPError
from .modules import Module

CATALOG_URL = "https://raw.githubusercontent.com/drynio88/drynio_calc/main/repository/catalog.json"
DECLARATIVE_URL = CATALOG_URL.replace('catalog.json', 'catalog-v2.json')
MAX_BYTES = 262144

def parse_catalog(raw, packages=False):
    if len(raw) > MAX_BYTES:
        raise ValueError("Catalog too large")
    data = json.loads(raw)
    if not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != 1 or not isinstance(data.get("modules"), list):
        raise ValueError("Unsupported catalog schema")
    modules, seen = [], set()
    for entry in data["modules"]:
        if not isinstance(entry, dict):
            raise ValueError("Invalid catalog entry")
        fields = {key: entry.get(key) for key in Module.__dataclass_fields__}
        if any(not isinstance(v, str) or not v.strip() for v in fields.values()):
            raise ValueError("Invalid module metadata")
        mid = fields["id"]
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", mid) or mid in seen:
            raise ValueError("Invalid or duplicate module ID")
        if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", fields["version"]):
            raise ValueError("Invalid version")
        seen.add(mid)
        module = Module(**fields)
        if packages:
            digest = entry.get("sha256")
            if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
                raise ValueError("Invalid package digest")
            modules.append((module, digest))
        else:
            modules.append(module)
    return modules

def fetch_catalog(packages=False):
    def fetch(url):
        with urlopen(url, timeout=10) as response:
            if response.geturl() != url:
                raise ValueError("Unexpected catalog URL")
            return parse_catalog(response.read(MAX_BYTES + 1), packages=packages)
    try:
        return fetch(DECLARATIVE_URL)
    except HTTPError as exc:
        if exc.code != 404:
            raise
        return fetch(CATALOG_URL)
