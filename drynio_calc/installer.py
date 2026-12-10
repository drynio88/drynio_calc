"""Verified data-only module installation. Never imports module code."""
from contextlib import contextmanager
import hashlib
import io
import os
import re
import shutil
import tempfile
import stat
import zipfile
from pathlib import Path
from urllib.request import urlopen
from .modules import discover
from .definitions import parse

MAX_PACKAGE = 4 * 1024 * 1024
BASE = "https://github.com/drynio88/drynio_calc/releases/download/"

@contextmanager
def mutation_lock(root):
    root = Path(root)
    if root.is_symlink():
        raise ValueError("Invalid module root")
    root.mkdir(parents=True, exist_ok=True)
    lock = root / ".mutation-lock"
    if lock.is_symlink() or (lock.exists() and not lock.is_file()):
        raise ValueError("Legacy or invalid lock requires inspection")
    with lock.open("a+b") as stream:
        if stream.tell() == 0:
            stream.write(b"0")
            stream.flush()
        stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise ValueError("Inna operacja trwa") from exc
        try:
            yield
        finally:
            stream.seek(0)
            if os.name == "nt":
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)

def _recover(root):
    root = Path(root)
    for backup in sorted(root.glob(".recovery-*")):
        mid = backup.name[len(".recovery-"):]
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", mid) or backup.is_symlink() or not backup.is_dir():
            raise ValueError("Invalid recovery directory")
        target = root / mid
        if target.is_symlink() or (target.exists() and not target.is_dir()):
            raise ValueError("Invalid recovery target")
        if not target.exists():
            backup.rename(target)
        else:
            # Keep the committed target; validate it before discarding backup.
            modules, _ = discover(root)
            if not any(m.id == mid for m in modules):
                raise ValueError("Invalid committed module; backup preserved")
            from .definitions import load_installed
            load_installed(root, mid)
            shutil.rmtree(backup)
    for stage in root.glob(".stage-*"):
        if stage.is_dir() and not stage.is_symlink():
            shutil.rmtree(stage)

def recover(root):
    with mutation_lock(root):
        _recover(root)

def install(root, module, digest, raw):
    with mutation_lock(root):
        _recover(root)
        _install(root, module, digest, raw)

def _install(root, module, digest, raw):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module.id):
        raise ValueError("Invalid ID")
    if len(raw) > MAX_PACKAGE or not re.fullmatch(r"[a-f0-9]{64}", digest) or hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("Package integrity failure")
    root = Path(root)
    if root.is_symlink():
        raise ValueError("Invalid module root")
    root.mkdir(parents=True, exist_ok=True)
    target = root / module.id
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError("Invalid target")
    with tempfile.TemporaryDirectory(dir=root, prefix='.stage-') as tmp:
        stage_root = Path(tmp) / "stage"
        stage_root.mkdir()
        stage = stage_root / module.id
        stage.mkdir()
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            entries = archive.infolist()
            names = [e.filename for e in entries]
            if len(names) != len(set(names)) or set(names) - {"manifest.json", "calculator.json"} or "manifest.json" not in names:
                raise ValueError("Invalid package contents")
            if sum(e.file_size for e in entries) > MAX_PACKAGE:
                raise ValueError("Expanded package too large")
            for entry in entries:
                mode = stat.S_IFMT(entry.external_attr >> 16)
                if entry.is_dir() or mode not in (0, stat.S_IFREG):
                    raise ValueError("Invalid archive entry type")
                (stage / entry.filename).write_bytes(archive.read(entry))
        definition = stage / "calculator.json"
        if definition.exists():
            parse(definition.read_bytes())
        found, errors = discover(stage_root)
        if errors or found != [module]:
            raise ValueError("Manifest mismatch")
        # Keep recovery data outside the temporary staging directory.
        backup = root / (".recovery-" + module.id)
        if backup.exists() or backup.is_symlink():
            raise ValueError("Previous update requires recovery")
        if target.exists():
            target.rename(backup)
        try:
            stage.rename(target)
        except OSError:
            if backup.exists():
                backup.rename(target)
            raise
        if backup.exists():
            shutil.rmtree(backup)

def remove(root, module_id):
    with mutation_lock(root):
        _recover(root)
        _remove(root, module_id)

def _remove(root, module_id):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module_id):
        raise ValueError("Invalid ID")
    root = Path(root)
    if root.is_symlink():
        raise ValueError("Invalid module root")
    target = root / module_id
    if target.is_symlink():
        raise ValueError("Invalid target")
    backup = root / ('.recovery-' + module_id)
    if backup.exists() or backup.is_symlink():
        raise ValueError('Previous update requires recovery')
    shutil.rmtree(target)

def download_install(root, module, digest):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", module.id) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", module.version):
        raise ValueError("Invalid package identity")
    url = BASE + f"{module.id}-{module.version}/{module.id}.zip"
    with urlopen(url, timeout=15) as response:
        raw = response.read(MAX_PACKAGE + 1)
    install(root, module, digest, raw)
