"""AZ1-06 is the fifth printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex"
DEPS = [
    "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex",
    "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex",
    "chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex",
    "chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex",
    "chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex",
    "chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex",
    "chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex",
    "chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex"
]
EXPECTED = [
    "az1:ch:local-cauchy",
    "az1:prop:cauchy-green-disk",
    "az1:lem:segment-subdivision",
    "az1:cor:collinear-cycle",
    "az1:lem:triangle-midpoint-subdivision",
    "az1:thm:cauchy-goursat-triangle",
    "az1:thm:cauchy-goursat-exception",
    "az1:thm:star-triangle-primitive",
    "az1:cor:cauchy-star-shaped",
    "az1:cor:local-primitive"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class LocalCauchyAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:5], DEPS[:4] + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 4)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:5]))
        self.assertNotIn("drafts/pl/complex_analysis_i/06-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-06")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-06")
        self.assertEqual(len(doc.labels), 10)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 30)
        self.assertEqual(len({ref.target for ref in qualified}), 18)
        self.assertEqual(len(local), 13)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-06")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
