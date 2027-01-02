"""Regression utilities for chapter-qualified Atlas references after book migration."""
import functools
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREFIX_BOOK = {
    "AA": "abstract_algebra", "AP": "commutative_algebra",
    "TG": "galois_theory", "TR": "representation_theory",
    "LA": "linear_algebra", "LST": "logic_and_set_theory",
    "AM1": "mathematical_analysis_i", "GRTOP": "topological_groups",
    "DA": "differential_algebra", "LIE": "lie_algebras",
    "ALG": "algebraic_geometry", "KAT": "category_theory", "DG": "differential_geometry_and_topology", "TOP": "algebraic_topology",
}
LABEL = re.compile(r"\\label\{([^{}]+)\}")
QUALIFIED = re.compile(r"\\atlasref\{([A-Z0-9]+-\d+)::([^{}]+)\}")
LOCAL = re.compile(r"\\(?:ref|eqref|autoref|pageref)\{([^{}]+)\}")

@functools.lru_cache(maxsize=None)
def chapter_labels(module):
    prefix, number = module.rsplit("-", 1)
    book_id = PREFIX_BOOK[prefix]
    catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
    book = next(b for b in catalog["books"] if b["id"] == book_id and b["language"] == "pl")
    paths = [ROOT / p for p in book["chapters"] if Path(p).name.startswith(number + "-")]
    if len(paths) != 1:
        raise AssertionError(f"Expected exactly one active chapter for {module}: {paths}")
    return LABEL.findall(paths[0].read_text(encoding="utf-8"))

def qualified_labels(source):
    result = []
    for module, label in QUALIFIED.findall(source):
        if chapter_labels(module).count(label) != 1:
            raise AssertionError(f"Unresolved or duplicate qualified target {module}::{label}")
        result.append(label)
    return result

def reference_labels(source):
    """Count ordinary and qualified references; validate each qualified target."""
    return LOCAL.findall(source) + qualified_labels(source)

class QualifiedReferenceRegression(unittest.TestCase):
    def test_correct_eisenstein_owner(self):
        self.assertEqual(reference_labels(r"\atlasref{AA-11::aa:tw:eisenstein}{Eisenstein}"),
                         ["aa:tw:eisenstein"])

    def test_wrong_owner_rejected(self):
        with self.assertRaises(AssertionError):
            reference_labels(r"\atlasref{AA-02::aa:tw:eisenstein}{Eisenstein}")
