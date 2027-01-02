"""AZ1-02: scoped parser, label and dependency acceptance."""
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex"
PREVIOUS = "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex"
DEPS = [
    PREVIOUS,
    "chapters/pl/mathematical_analysis_i/05-liczby-zespolone.tex",
    "chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex",
    "chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex",
    "chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex",
]


class ComplexDifferentiabilityAcceptance(unittest.TestCase):
    def test_book_order(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:2], [PREVIOUS, CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        first = r"\input{../../" + PREVIOUS + "}"
        second = r"\input{../../" + CHAPTER + "}"
        self.assertEqual(source.count(first), 1)
        self.assertEqual(source.count(second), 1)
        self.assertLess(source.index(first), source.index(second))

    def test_scoped_parser_and_resolver(self):
        docs = [parse_document((ROOT / p).read_text(encoding="utf-8"), p)
                for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-02")
        self.assertEqual(len(doc.labels), 22)
        self.assertEqual(len({label.name for label in doc.labels}), 22)
        self.assertIn("az1:cor:wirtinger-holomorphic", {label.name for label in doc.labels})
        self.assertIn("az1:cor:holomorphic-algebra", {label.name for label in doc.labels})
        self.assertIn("az1:cor:wirtinger-forms", {label.name for label in doc.labels})
        self.assertIn("az1:cor:wirtinger-conjugation", {label.name for label in doc.labels})
        self.assertIn("az1:thm:local-holomorphic-inverse-c1", {label.name for label in doc.labels})
        self.assertIn("az1:thm:wirtinger-curve-chain", {label.name for label in doc.labels})
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 10)
        self.assertEqual(len(local), 14)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, doc.id)


if __name__ == "__main__":
    unittest.main()
