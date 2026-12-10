"""AZ1-04: stable identity, eighteenth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex"
DEPS = [
    "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex",
    "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex",
    "chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex",
    "chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex",
    "chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex",
    "chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex",
    "chapters/pl/complex_analysis_i/09-analitycznosc.tex",
    "chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex",
    "chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex",
    "chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex",
    "chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex",
    "chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex",
    "chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex",
    "chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex",
    "chapters/pl/complex_analysis_i/16-teoria-residuow.tex",
    "chapters/pl/complex_analysis_i/17-zasada-argumentu.tex",
    "chapters/pl/complex_analysis_i/18-zastosowania-residuow.tex",
]
EXTERNAL_DEPS = [
    "chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex",
]
EXPECTED = [
    "az1:ch:mobius",
    "az1:sec:mobius-definition",
    "az1:def:mobius",
    "az1:thm:mobius-group",
    "az1:thm:mobius-generators",
    "az1:thm:mobius-local-derivative",
    "az1:sec:cross-ratio",
    "az1:def:cross-ratio",
    "az1:thm:cross-ratio-normalization",
    "az1:thm:cross-ratio-invariance",
    "az1:thm:mobius-three-points",
    "az1:thm:cross-ratio-permutations",
    "az1:sec:generalized-circles",
    "az1:def:generalized-circle",
    "az1:thm:generalized-circle-hermitian",
    "az1:thm:mobius-generalized-circles",
    "az1:cor:mobius-circle-line",
    "az1:thm:generalized-circle-three-points",
    "az1:cor:cross-ratio-real-circle",
    "az1:sec:mobius-classification",
    "az1:def:mobius-fixed-point",
    "az1:thm:mobius-fixed-points",
    "az1:def:mobius-conjugacy",
    "az1:thm:mobius-normal-forms",
    "az1:def:mobius-types",
    "az1:thm:mobius-conjugacy-class",
    "az1:def:mobius-trace-invariant",
    "az1:thm:mobius-trace-classification",
    "az1:thm:mobius-iteration",
    "az1:sec:mobius-models",
    "az1:def:cayley-transform",
    "az1:thm:cayley-biholomorphism",
    "az1:def:mobius-disk-phi",
    "az1:thm:mobius-disk-phi",
    "az1:cor:mobius-disk-transitivity",
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class MobiusAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:18], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 17)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:17]))
        self.assertNotIn("drafts/pl/complex_analysis_i/04-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-04")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-04")
        self.assertEqual(len(doc.labels), 35)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 13)
        self.assertEqual(len({ref.target for ref in qualified}), 9)
        self.assertEqual(len(local), 52)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-04")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
