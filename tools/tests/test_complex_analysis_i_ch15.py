"""AZ1-15 is the fourteenth printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex"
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
    "chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex"
]
EXPECTED = [
    "az1:ch:meromorphic-functions",
    "az1:def:riemann-sphere-charts",
    "az1:prop:riemann-sphere-transitions",
    "az1:def:sphere-holomorphic-map",
    "az1:def:meromorphic-function",
    "az1:prop:sphere-identity",
    "az1:thm:meromorphic-characterizations",
    "az1:ex:meromorphic-quotient-cancellation",
    "az1:thm:meromorphic-local-factorization",
    "az1:def:meromorphic-order",
    "az1:thm:meromorphic-field",
    "az1:thm:meromorphic-order-rules",
    "az1:thm:meromorphic-derivative",
    "az1:ex:meromorphic-order-arithmetic",
    "az1:ex:meromorphic-derivative-orders",
    "az1:def:singularity-at-infinity",
    "az1:thm:infinity-singularity-characterization",
    "az1:thm:entire-infinity-classification",
    "az1:ex:infinity-singularity-types",
    "az1:ex:meromorphic-unbounded-poles",
    "az1:def:rational-function",
    "az1:thm:rational-extension-orders",
    "az1:thm:sphere-meromorphic-rational",
    "az1:cor:rational-order-balance",
    "az1:ex:rational-order-balance"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class MeromorphicFunctionsAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:14], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 13)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:14]))
        self.assertNotIn("drafts/pl/complex_analysis_i/15-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-15")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-15")
        self.assertEqual(len(doc.labels), 25)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 29)
        self.assertEqual(len({ref.target for ref in qualified}), 21)
        self.assertEqual(len(local), 35)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-15")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
