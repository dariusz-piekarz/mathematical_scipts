"""AZ1-17 is the sixteenth printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/17-zasada-argumentu.tex"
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
    "chapters/pl/complex_analysis_i/16-teoria-residuow.tex"
]
EXPECTED = [
    "az1:ch:argument-principle",
    "az1:def:logarithmic-derivative",
    "az1:thm:logarithmic-derivative-residue",
    "az1:def:chain-image",
    "az1:prop:chain-image",
    "az1:cor:logarithmic-cycle-index",
    "az1:thm:argument-principle",
    "az1:def:zero-pole-count",
    "az1:cor:argument-principle-count",
    "az1:thm:rouche",
    "az1:cor:rouche-disc",
    "az1:thm:zero-count-stability",
    "az1:cor:local-zero-stability",
    "az1:thm:continuous-simple-zero"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class ArgumentPrincipleAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:16], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 15)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:16]))
        self.assertNotIn("drafts/pl/complex_analysis_i/17-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-17")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-17")
        self.assertEqual(len(doc.labels), 14)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 33)
        self.assertEqual(len({ref.target for ref in qualified}), 30)
        self.assertEqual(len(local), 20)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-17")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
