"""Data-only calculator schema v1."""
import json
import re
from .expressions import evaluate, number

MAX_DEFINITION = 65536

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result

def label(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 160:
        raise ValueError("Invalid label")
    return value

def parse(raw):
    if len(raw) > MAX_DEFINITION:
        raise ValueError("Definition too large")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except RecursionError as exc:
        raise ValueError("Definition too deep") from exc
    if not isinstance(data, dict) or set(data) != {"schema", "fields", "outputs"} or type(data["schema"]) is not int or data["schema"] != 1:
        raise ValueError("Unsupported definition")
    fields, outputs = data["fields"], data["outputs"]
    if not isinstance(fields, list) or not 1 <= len(fields) <= 32 or not isinstance(outputs, list) or not 1 <= len(outputs) <= 32:
        raise ValueError("Invalid field or output count")
    defaults = {}
    for field in fields:
        if not isinstance(field, dict) or set(field) != {"id","label","default","min","max","integer"}:
            raise ValueError("Invalid field")
        key = field["id"]
        if not isinstance(key,str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,63}",key) or key in defaults:
            raise ValueError("Invalid field ID")
        label(field["label"])
        lo, hi, default = (number(field[k]) for k in ("min","max","default"))
        if type(field["integer"]) is not bool or not lo <= default <= hi or (field["integer"] and not default.is_integer()):
            raise ValueError("Invalid field range")
        defaults[key] = default
    for output in outputs:
        if not isinstance(output,dict) or set(output) != {"label","expression"}:
            raise ValueError("Invalid output")
        label(output["label"])
        evaluate(output["expression"], defaults)
    return data

def calculate(data, values):
    expected = {field["id"] for field in data["fields"]}
    if set(values) != expected:
        raise ValueError("Incorrect inputs")
    clean = {}
    for field in data["fields"]:
        key = field["id"]
        value = number(values[key])
        if not field["min"] <= value <= field["max"] or (field["integer"] and not value.is_integer()):
            raise ValueError("Invalid value: " + field["label"])
        clean[key] = value
    return [(output["label"], evaluate(output["expression"],clean)) for output in data["outputs"]]


def load_installed(root, module_id):
    from pathlib import Path
    if not isinstance(module_id,str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,63}",module_id):
        raise ValueError("Invalid module ID")
    root = Path(root)
    folder = root / module_id
    path = folder / "calculator.json"
    if root.is_symlink() or folder.is_symlink() or path.is_symlink():
        raise ValueError("Invalid module path")
    if not path.exists():
        return None
    if not path.is_file():
        raise ValueError("Invalid definition file")
    with path.open("rb") as stream:
        return parse(stream.read(MAX_DEFINITION + 1))
