"""AZ1-09 is the seventh printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/09-analitycznosc.tex"
DEPS = [
    "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex",
    "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex",
    "chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex",
    "chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex",
    "chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex",
    "chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex",
    "chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex",
    "chapters/pl/mathematical_analysis_ii/11-szeregi-potegowe.tex",
    "chapters/pl/general_topology/08-spojnosc.tex"
]
EXPECTED = [
    "az1:ch:analyticity",
    "az1:thm:taylor-disk",
    "az1:cor:taylor-domain-radius",
    "az1:cor:taylor-coefficient-estimates",
    "az1:def:complex-analytic",
    "az1:thm:holomorphic-analytic",
    "az1:cor:analytic-coefficients",
    "az1:thm:local-zero-factorization",
    "az1:def:zero-multiplicity",
    "az1:cor:zero-multiplicity-characterization",
    "az1:thm:identity-principle",
    "az1:cor:isolated-zeros",
    "az1:cor:identity-by-derivatives",
    "az1:cor:local-holomorphic-inverse",
    "az1:thm:local-power-form",
    "az1:cor:local-fiber-cardinality",
    "az1:cor:local-injectivity"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class AnalyticityAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:7], DEPS[:6] + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 6)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith(("04-", "07-")) for p in inputs[:7]))
        self.assertNotIn("drafts/pl/complex_analysis_i/09-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-09")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-09")
        self.assertEqual(len(doc.labels), 17)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 38)
        self.assertEqual(len({ref.target for ref in qualified}), 28)
        self.assertEqual(len(local), 25)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-09")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
