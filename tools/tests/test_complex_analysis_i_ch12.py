"""AZ1-12 is the eleventh printed chapter with independent stable identity."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex"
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
    "chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex",
    "chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex",
    "chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex",
    "chapters/pl/distribution_theory/21-rozwiazania-fundamentalne.tex",
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex",
    "chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex",
    "chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex",
    "chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex",
    "chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex",
    "chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex",
    "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
    "chapters/pl/general_topology/11-zupelnosc-i-twierdzenie-bairea.tex"
]
EXPECTED = [
    "az1:ch:dbar",
    "az1:def:dbar-distribution",
    "az1:prop:dbar-transpose",
    "az1:prop:dbar-classical",
    "az1:prop:dbar-laplacian",
    "az1:lem:cauchy-fundamental-kernel",
    "az1:thm:dbar-fundamental",
    "az1:def:cauchy-transform",
    "az1:thm:cauchy-transform-solution",
    "az1:prop:cauchy-transform-bounded",
    "az1:cor:cauchy-transform-smooth",
    "az1:prop:cauchy-transform-exterior",
    "az1:thm:distributional-holomorphy",
    "az1:cor:weak-holomorphic-function",
    "az1:thm:dbar-local-solvability",
    "az1:cor:dbar-solution-difference",
    "az1:thm:local-dolbeault",
    "az1:lem:rectangle-morera",
    "az1:lem:rectangle-reduction",
    "az1:lem:lm-interval",
    "az1:lem:lm-rectangle",
    "az1:thm:looman-menchoff"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class DbarAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:11], DEPS[:10] + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 10)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("04-") for p in inputs[:11]))
        self.assertNotIn("drafts/pl/complex_analysis_i/12-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-12")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-12")
        self.assertEqual(len(doc.labels), 22)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 33)
        self.assertEqual(len({ref.target for ref in qualified}), 32)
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
                self.assertEqual(result.owner.document_id, "AZ1-12")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
