"""Report references affected by the AL/TS split."""
from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[1]
books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
owners = {}
for book in books:
    if book["id"] not in ("linear_algebra", "control_theory"):
        continue
    for path in book["chapters"]:
        for label in re.findall(r"\\label\{([^}]+)\}", (ROOT / path).read_text(encoding="utf-8")):
            owners[label] = book["id"]

for book in books:
    entry = ROOT / book["entrypoint"]
    if not entry.is_file():
        continue
    preamble = entry.read_text(encoding="utf-8")
    for path in book["chapters"]:
        source = ROOT / path
        if not source.is_file():
            continue
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("%"):
                continue
            for label in re.findall(r"\\(?:ref|eqref|autoref|pageref|cref|Cref)\{([^}]+)\}", line):
                owner = owners.get(label)
                if owner and owner != book["id"]:
                    imported = bool(re.search(r"\\externaldocument(?:\[[^]]*\])?\{(?:[^}]*[/])?" + owner + r"\}", preamble))
                    if not imported:
                        print(f"{path}:{number}: {label} -> {owner}: check external import")
