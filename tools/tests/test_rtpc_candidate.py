"""Static regression checks for the RTPC migration candidate.

Run from any directory: python tools/tests/test_rtpc_candidate.py.
This deliberately does not require active catalogue registration.
"""
from pathlib import Path
import collections
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "books/pl/extended_differentiation_integration.tex"
BASE = ROOT / "shared/pl/extended_differentiation_integration/candidate"
LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref)\{([^}]+)\}")
INPUT = re.compile(r"\\input\{([^}]+)\}")
ATLAS = re.compile(r"\\atlasref\{([A-Z0-9]+)-([0-9]+)::([^}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")
SOURCE_DIR = {
    "ME": "measure_theory",
    "DG": "differential_geometry_and_topology",
    "DT": "distribution_theory",
    "LA": "linear_algebra",
    "AM1": "mathematical_analysis_i",
    "AM2": "mathematical_analysis_ii",
    "AMII": "mathematical_analysis_ii",
    "AF": "functional_analysis",
    "FA": "functional_analysis",
    "PDE": "partial_differential_equations",
}
# All declared external documents are also built by the candidate workflow.
EXTERNAL_BOOKS = (
    "mathematical_analysis_i", "functional_analysis",
    "measure_theory",
)

def uncomment(s):
    return re.sub(r"(?<!\\)%[^\n]*", "", s)

def read(p):
    return uncomment(p.read_text(encoding="utf-8"))

def labels(s):
    return LABEL.findall(s)

class Candidate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.master = read(MASTER)
        cls.paths = [(MASTER.parent / p).resolve() for p in INPUT.findall(cls.master)]
        cls.sources = {p: read(p) for p in cls.paths}
        cls.local = set(labels(cls.master))
        for s in cls.sources.values():
            cls.local.update(labels(s))

    def test_inputs(self):
        self.assertEqual(len(self.paths), len(set(self.paths)))
        self.assertGreaterEqual(len(self.paths), 21)
        self.assertEqual(set(self.paths), set(BASE.glob("*.tex")))

    def test_unique_labels(self):
        count = collections.Counter(labels(self.master))
        for s in self.sources.values():
            count.update(labels(s))
        self.assertEqual({k:v for k,v in count.items() if v>1}, {})
        print("RTPC unique labels:", len(count))

    def test_internal_and_imported_refs(self):
        imports = set(re.findall(r"\\rtpcimport\{([^}]+)\}", self.master))
        missing = {}
        for p,s in self.sources.items():
            unresolved = set(REF.findall(s)) - self.local - imports
            if unresolved:
                missing[p.name] = sorted(unresolved)
        self.assertEqual(missing, {})
        external = set()
        for book in EXTERNAL_BOOKS:
            for p in (ROOT / "chapters/pl" / book).rglob("*.tex"):
                external.update(labels(read(p)))
            external.update(labels(read(ROOT / "books/pl" / (book + ".tex"))))
        self.assertEqual(imports - external, set())

    def test_audited_external_atlas_refs(self):
        audited = list(BASE.glob("new-0[456]-*.tex"))
        audited += list(BASE.glob("new-00*.tex"))
        audited += list(BASE.glob("new-11-*.tex"))
        audited += list(BASE.glob("am1-3[67]-*.tex"))
        audited += list(BASE.glob("am1-3[89]-*.tex"))
        audited += list(BASE.glob("am1-41-*.tex"))
        audited += list(BASE.glob("am1-40-*.tex"))
        audited += list(BASE.glob("new-02-*.tex"))
        audited += list(BASE.glob("am1-42-*.tex"))
        audited += list(BASE.glob("am1-43-*.tex"))
        audited += list(BASE.glob("af-14-*.tex"))
        audited += list(BASE.glob("af-15-*.tex"))
        audited += list(BASE.glob("am2-10-*.tex"))
        audited += list(BASE.glob("am2-25-*.tex"))
        audited += list(BASE.glob("af-15A-*.tex"))
        audited += list(BASE.glob("af-15B-calki-*.tex"))
        audited += list(BASE.glob("af-15B-birkhoff.tex"))
        audited += list(BASE.glob("af-15B-dunford.tex"))
        audited += list(BASE.glob("af-15B-pettis.tex"))
        audited += list(BASE.glob("af-15B-gelfand.tex"))
        audited += list(BASE.glob("af-15B-miary-i-porownanie-calek.tex"))
        audited += list(BASE.glob("af-15B-rozniczkowanie-calek-wektorowych.tex"))
        audited += list(BASE.glob("new-01-*.tex"))
        for p in sorted(audited):
            for prefix,num,label in ATLAS.findall(read(p)):
                with self.subTest(file=p.name, label=label):
                    self.assertIn(prefix, SOURCE_DIR, f"Unknown atlas prefix: {prefix}")
                    matches = list((ROOT / "chapters/pl" / SOURCE_DIR[prefix]).glob(num + "-*.tex"))
                    self.assertEqual(len(matches), 1)
                    self.assertIn(label, labels(read(matches[0])))

    def test_balanced_environments(self):
        for p,s in self.sources.items():
            with self.subTest(file=p.name):
                stack = []
                for action,name in ENV.findall(s):
                    if action == "begin":
                        stack.append(name)
                    else:
                        self.assertTrue(stack, name)
                        self.assertEqual(stack.pop(), name)
                self.assertEqual(stack, [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
