"""Local module metadata discovery. No downloaded code is executed."""
from dataclasses import dataclass
from pathlib import Path
import json
import re

@dataclass(frozen=True)
class Module:
    id: str
    name: str
    version: str
    category: str
    description: str

def discover(root: Path):
    modules, errors = [], []
    if root.is_symlink():
        return modules, ["Invalid module root"]
    if not root.exists():
        return modules, errors
    for folder in sorted(root.iterdir()):
        if folder.name.startswith(".recovery-"):
            errors.append(f"{folder.name}: Previous update requires recovery")
            continue
        if folder.name.startswith("."):
            continue
        if not folder.is_dir() or folder.is_symlink():
            continue
        try:
            manifest = folder / "manifest.json"
            if manifest.is_symlink() or not manifest.is_file() or manifest.stat().st_size > 65536:
                raise ValueError("Invalid manifest file")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            fields = {key: data[key] for key in Module.__dataclass_fields__}
            if any(not isinstance(v, str) or not v.strip() for v in fields.values()):
                raise ValueError("Invalid metadata")
            if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", fields["id"]) or fields["id"] != folder.name:
                raise ValueError("Invalid module ID")
            if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", fields["version"]):
                raise ValueError("Invalid version")
            modules.append(Module(**fields))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errors.append(f"{folder.name}: {exc}")
    return modules, errors

def module_directory():
    return Path.home() / ".drynio_calc" / "modules"
