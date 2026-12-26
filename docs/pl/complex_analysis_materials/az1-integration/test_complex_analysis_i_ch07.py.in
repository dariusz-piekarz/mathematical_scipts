"""AZ1-07 is the tenth printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex"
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
    "chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex",
    "chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex",
    "chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex"
]
EXPECTED = [
    "az1:ch:global-cauchy",
    "az1:prop:complex-green",
    "az1:thm:cauchy-pompeiu",
    "az1:cor:cauchy-smooth-boundary",
    "az1:def:winding-number",
    "az1:thm:winding-integer",
    "az1:thm:winding-local-constancy",
    "az1:cor:winding-operations",
    "az1:def:contour-cycle",
    "az1:lem:cycle-decomposition",
    "az1:def:cycle-index",
    "az1:lem:square-index",
    "az1:lem:separating-cycle",
    "az1:thm:global-cauchy",
    "az1:cor:global-cauchy-derivatives",
    "az1:cor:global-cauchy-path",
    "az1:lem:winding-close-paths",
    "az1:lem:polygonal-loop-approximation",
    "az1:def:continuous-winding-number",
    "az1:thm:continuous-winding-stability",
    "az1:thm:winding-homotopy",
    "az1:cor:cauchy-null-homotopy",
    "az1:def:holomorphic-function-log-root",
    "az1:thm:holomorphic-log-criterion",
    "az1:prop:logarithmic-periods",
    "az1:thm:holomorphic-root-criterion",
    "az1:thm:simply-connected-analytic-criteria"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class GlobalCauchyAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:10], DEPS[:9] + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 9)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:10]))
        self.assertNotIn("drafts/pl/complex_analysis_i/07-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-07")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-07")
        self.assertEqual(len(doc.labels), 27)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 56)
        self.assertEqual(len({ref.target for ref in qualified}), 37)
        self.assertEqual(len(local), 29)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-07")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
