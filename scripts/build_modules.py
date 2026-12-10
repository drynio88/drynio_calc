"""Build release ZIPs and matching catalog; run from repository root."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

MODULES = [
    ("cctv_storage", "Pojemność dysków CCTV", "Szacowanie miejsca na nagrania"),
    ("poe", "Budżet PoE", "Moc urządzeń i zapas"),
    ("bandwidth", "Przepustowość sieci", "Łączny bitrate kamer"),
    ("dori", "DORI", "Gęstość pikseli i szerokość sceny"),
]

def build():
    output = Path("dist/modules")
    output.mkdir(parents=True, exist_ok=True)
    entries = []
    for mid, name, description in MODULES:
        manifest = dict(id=mid, name=name, version="1.0.0", category="CCTV", description=description)
        path = output / f"{mid}.zip"
        with ZipFile(path, "w") as archive:
            archive.writestr(ZipInfo("manifest.json"), json.dumps(manifest, ensure_ascii=False).encode("utf-8"))
        entries.append(dict(manifest, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    (output / "catalog.json").write_text(json.dumps(dict(schema=1, modules=entries), ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

if __name__ == "__main__":
    build()
