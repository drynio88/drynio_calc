"""Build release ZIPs and matching catalog; run from repository root."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo
from scripts.cctv_definitions import DEFINITIONS
from drynio_calc.definitions import parse
from scripts.engineering_definitions import DEFINITIONS as ENGINEERING, MODULES as NEW_MODULES

from scripts.packaging_definitions import DEFINITIONS as PACKAGING, MODULES as PACKAGING_MODULES

MODULES = [
    ("cctv_storage", "CCTV Storage", "Estimate recording storage requirements."),
    ("poe", "PoE Budget", "Calculate device power and reserve."),
    ("bandwidth", "Network Bandwidth", "Calculate aggregate camera bitrate."),
    ("dori", "DORI", "Estimate pixel density and scene widths."),
]

def build():
    output = Path("dist/modules")
    output.mkdir(parents=True, exist_ok=True)
    entries = []
    for mid, name, description, category, version in [(m,n,d,"CCTV","1.2.0") for m,n,d in MODULES] + NEW_MODULES + PACKAGING_MODULES:
        manifest = dict(id=mid, name=name, version=version, category=category, description=description)
        path = output / f"{mid}.zip"
        with ZipFile(path, "w") as archive:
            archive.writestr(ZipInfo("manifest.json"), json.dumps(manifest, ensure_ascii=False).encode("utf-8"))
            raw = json.dumps((DEFINITIONS | ENGINEERING | PACKAGING)[mid], ensure_ascii=False).encode("utf-8")
            parse(raw)
            archive.writestr(ZipInfo("calculator.json"), raw)
        entries.append(dict(manifest, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    (output / "catalog.json").write_text(json.dumps(dict(schema=1, modules=entries), ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

if __name__ == "__main__":
    build()
