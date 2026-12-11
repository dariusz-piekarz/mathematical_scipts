"""AZ1-19: stable identity, twenty-third printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex"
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
    "chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex",
    "chapters/pl/complex_analysis_i/25-odwzorowania-konforemne.tex",
    "chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex",
    "chapters/pl/complex_analysis_i/27-rodziny-normalne.tex",
    "chapters/pl/complex_analysis_i/19-twierdzenie-riemanna-o-odwzorowaniu.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex",
    "chapters/pl/mathematical_analysis_ii/17-pochodne-wyzszych-rzedow.tex",
    "chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex",
    "chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex"
]
EXPECTED = [
    "az1:ch:harmonic-functions",
    "az1:sec:harmonic-holomorphic",
    "az1:def:harmonic-function",
    "az1:prop:harmonic-wirtinger",
    "az1:cor:holomorphic-harmonic-components",
    "az1:prop:harmonic-complex-derivative",
    "az1:prop:harmonic-holomorphic-composition",
    "az1:sec:harmonic-conjugates",
    "az1:def:harmonic-conjugate",
    "az1:cor:harmonic-local-real-part",
    "az1:cor:harmonic-log-modulus",
    "az1:thm:harmonic-conjugate-criterion",
    "az1:thm:harmonic-simply-connected",
    "az1:sec:harmonic-mean-value",
    "az1:cor:harmonic-local-expansion",
    "az1:thm:harmonic-mean-value",
    "az1:thm:harmonic-continuous-means",
    "az1:sec:harmonic-maximum-minimum",
    "az1:thm:harmonic-strong-maximum-minimum",
    "az1:cor:harmonic-boundary-extrema",
    "az1:cor:harmonic-dirichlet-uniqueness"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class HarmonicFunctionsAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:23], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 22)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("19-") for p in inputs[:22]))
        self.assertNotIn("drafts/pl/complex_analysis_i/28-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-19")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-19")
        self.assertEqual(len(doc.labels), 21)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 30)
        self.assertEqual(len({ref.target for ref in qualified}), 25)
        self.assertEqual(len(local), 17)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-19")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
