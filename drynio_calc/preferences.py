import json
import os
import tempfile
from pathlib import Path

THEMES = ("system", "light", "dark")

def preferences_path():
    return Path.home() / ".drynio_calc" / "preferences.json"

def load_theme(path):
    try:
        with Path(path).open("rb") as stream:
            data = json.loads(stream.read(4097))
        theme = data.get("theme") if isinstance(data, dict) else None
        return theme if theme in THEMES else "system"
    except (OSError, ValueError, RecursionError):
        return "system"

def save_theme(path, theme):
    if theme not in THEMES:
        raise ValueError("Invalid theme")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        try:
            stream.write(json.dumps({"theme": theme}).encode("utf-8"))
            stream.close()
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
