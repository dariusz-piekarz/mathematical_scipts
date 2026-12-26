"""AZ1-05 is the fourth printed chapter; stable source identity is not display order."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex"
DEPS = [
    "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex",
    "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex",
    "chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex",
    "chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex",
    "chapters/pl/mathematical_analysis_ii/29-calka-lebesguea-w-rn.tex",
    "chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex",
    "chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex"
]
EXPECTED = [
    "az1:ch:complex-integration",
    "az1:def:path",
    "az1:def:contour-integral",
    "az1:thm:contour-real-components",
    "az1:thm:contour-estimate",
    "az1:thm:contour-reparam",
    "az1:prop:contour-concatenation",
    "az1:def:standard-paths",
    "az1:cor:segment-integral",
    "az1:def:triangle-boundary",
    "az1:def:complex-primitive",
    "az1:thm:contour-fundamental",
    "az1:thm:contour-primitive-criterion",
    "az1:thm:circle-powers",
    "az1:cor:reciprocal-no-primitive",
    "az1:ex:integral-log-segment",
    "az1:cor:contour-uniform-limit",
    "az1:thm:circle-cauchy-kernel"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class ComplexIntegrationAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:4], DEPS[:3] + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 3)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:4]))
        self.assertNotIn("drafts/pl/complex_analysis_i/05-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-05")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-05")
        self.assertEqual(len(doc.labels), 18)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 24)
        self.assertEqual(len({ref.target for ref in qualified}), 20)
        self.assertEqual(len(local), 19)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-05")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
