"""Retarget the first three historical AF regression suites to canonical RTPC.

Preserve mathematical assertions; revise only source ownership and exact
structural inventories to match the expanded audited chapters.
"""
import argparse
from pathlib import Path
import json


def replace_once(s, old, new):
    if s.count(old) != 1:
        raise ValueError(f"Unexpected test source: {old}")
    return s.replace(old, new, 1)


def migrate(root):
    root = root.resolve()
    structure = json.loads((Path(__file__).resolve().parents[2] /
                            "catalog/extended_differentiation_integration_structure.json").read_text())
    targets = {row["module"]: row["path"] for row in structure["chapters"]}
    tests = root / "tools/tests"
    for old, module in (("14", "RTPC-17"), ("15", "RTPC-18"), ("15a", "RTPC-21")):
        path = tests / f"test_functional_analysis_ch{old}.py"
        s = path.read_text(encoding="utf-8")
        target = targets[module]
        if not (root / target).is_file():
            raise ValueError(f"Missing canonical target {target}")
        if old == "14":
            s = replace_once(s, 'CHAPTERS = ROOT / "chapters/pl/functional_analysis"',
                             'CHAPTERS = ROOT / "chapters/pl/extended_differentiation_integration"')
            s = replace_once(s, 'SOURCE = CHAPTERS / "14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex"',
                             'SOURCE = ROOT / "' + target + '"')
            s = replace_once(s, '"proof": 15, "twierdzenie": 8, "stwierdzenie": 6,',
                             '"proof": 18, "twierdzenie": 9, "stwierdzenie": 8,')
            s = replace_once(s, '"lemat": 1, "definicja": 8, "przyklad": 10, "uwaga": 4,',
                             '"lemat": 1, "definicja": 8, "przyklad": 11, "uwaga": 4,')
            old_context = '''        texts = [
            next(CHAPTERS.glob(f"{i:02d}-*.tex")).read_text(encoding="utf-8")
            for i in range(1, 15)
        ]
        texts.append((CHAPTERS / "15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex").read_text(encoding="utf-8"))'''
            s = replace_once(s, old_context, '''        paths = sorted(CHAPTERS.glob("*.tex"))
        self.assertEqual(len(paths), 34)
        texts = [p.read_text(encoding="utf-8") for p in paths]''')
            s = replace_once(s, 'self.source)), 36)', 'self.source)), 40)')
            s = replace_once(s, 'self.assertEqual(len(refs), 5)', 'self.assertEqual(len(refs), 7)')
        else:
            import re
            pattern = r'chapters/pl/functional_analysis/(?:15-|15A-)[^"]+\.tex'
            matches = re.findall(pattern, s)
            if len(matches) != 1:
                raise ValueError(f"Unexpected source paths in {path}")
            s = replace_once(s, matches[0], target)
        compile(s, str(path), "exec")
        path.write_text(s, encoding="utf-8")
        print(f"{path.name} -> {module}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    migrate(p.parse_args().source_root)
