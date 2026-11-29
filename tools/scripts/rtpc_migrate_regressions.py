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


def migrate_vector_integrals(root, targets):
    path = root / "tools/tests/test_functional_analysis_ch15b.py"
    s = path.read_text(encoding="utf-8")
    old_source = 'SOURCE = Path(__file__).resolve().parents[2] / "chapters/pl/functional_analysis/15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex"'
    header = '''ROOT = Path(__file__).resolve().parents[2]
RTPC_PATHS = ''' + repr({k: targets[k] for k in ("RTPC-17", "RTPC-18", "RTPC-21", *(f"RTPC-{i}" for i in range(22, 29)))}) + '''

def read_module(module):
    return (ROOT / RTPC_PATHS[module]).read_text(encoding="utf-8")

def read_vector_integrals():
    return "\\n".join(read_module(f"RTPC-{i}") for i in range(22, 29))
'''
    s = replace_once(s, old_source, header)
    s = s.replace('SOURCE.read_text(encoding="utf-8")', 'read_vector_integrals()')
    s = replace_once(s, 'source = (SOURCE.parent / name).read_text(encoding="utf-8")',
                     'source = read_vector_integrals() if name == "RTPC-22–28" else read_module(name)')
    for old, module in (
        ("14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex", "RTPC-17"),
        ("15-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex", "RTPC-18"),
        ("15A-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex", "RTPC-21"),
        ("15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex", "RTPC-22–28"),
    ):
        s = s.replace('("' + old + '", (', '("' + module + '", (')
    s = replace_once(s, 'source = (SOURCE.parent / "14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex").read_text(encoding="utf-8")',
                     'source = read_module("RTPC-17")')
    s = replace_once(s, 'measure_source = (SOURCE.parent.parent / "measure_theory" /',
                     'measure_source = (ROOT / "chapters/pl/measure_theory" /')
    s = replace_once(s, r'\atlasref{FA-15B::sec:birkhoff15b}', r'\atlasref{RTPC-23::sec:birkhoff15b}')
    # The former subsection titles became chapter-level divisions.
    # Check order and independence by real definition ownership, not titles.
    start = s.index("        headings = [", s.index("def test_vector_integral_order_and_independent_birkhoff_construction"))
    end = s.index("        for label in (", start)
    s = s[:start] + '''        ordered_definitions = (
            "def:measurability15b", "def:bochner15b", "def:birkhoff15b",
            "def:dunford15b", "def:pettis15b", "def:weakstar-measurable15b",
        )
        positions = [source.index(r"\\label{" + label + "}") for label in ordered_definitions]
        self.assertEqual(positions, sorted(positions))
        for module, label in zip(("RTPC-22", "RTPC-22", "RTPC-23", "RTPC-24", "RTPC-25", "RTPC-26"),
                                 ordered_definitions):
            self.assertIn(r"\\label{" + label + "}", read_module(module))
        core = read_module("RTPC-23")
''' + s[end:]
    if "SOURCE" in s:
        raise ValueError("Unmigrated AF15B source access")
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")
    print(f"{path.name} -> RTPC-22–28")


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

    migrate_vector_integrals(root, targets)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    migrate(p.parse_args().source_root)
