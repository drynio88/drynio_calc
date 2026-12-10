"""Verified data-only module installation. Never imports module code."""
import hashlib
import io
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from urllib.request import urlopen
from .modules import discover

MAX_PACKAGE = 4 * 1024 * 1024
BASE = "https://github.com/drynio88/drynio_calc/releases/download/"

def install(root, module, digest, raw):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module.id):
        raise ValueError("Invalid ID")
    if len(raw) > MAX_PACKAGE or not re.fullmatch(r"[a-f0-9]{64}", digest) or hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Package integrity failure")
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    target = root / module.id
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError("Invalid target")
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp) / module.id
        stage.mkdir()
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            entries = archive.infolist()
            names = [e.filename for e in entries]
            if len(names) != len(set(names)) or set(names) - {"manifest.json", "calculator.py", "view.py"} or "manifest.json" not in names:
                raise ValueError("Invalid package contents")
            if sum(e.file_size for e in entries) > MAX_PACKAGE:
                raise ValueError("Expanded package too large")
            for entry in entries:
                (stage / entry.filename).write_bytes(archive.read(entry))
        found, errors = discover(Path(tmp))
        if errors or found != [module]:
            raise ValueError("Manifest mismatch")
        backup = Path(tmp) / "backup"
        if target.exists():
            target.rename(backup)
        try:
            stage.rename(target)
        except OSError:
            if backup.exists():
                backup.rename(target)
            raise

def remove(root, module_id):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module_id):
        raise ValueError("Invalid ID")
    target = Path(root) / module_id
    if target.is_symlink():
        raise ValueError("Invalid target")
    shutil.rmtree(target)

def download_install(root, module, digest):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module.id) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", module.version):
        raise ValueError("Invalid package identity")
    url = BASE + f"{module.id}-{module.version}/{module.id}.zip"
    with urlopen(url, timeout=15) as response:
        raw = response.read(MAX_PACKAGE + 1)
    install(root, module, digest, raw)
