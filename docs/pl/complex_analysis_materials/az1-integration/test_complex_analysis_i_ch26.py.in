"""AZ1-26: stable identity, twentieth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex"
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
    "chapters/pl/complex_analysis_i/25-odwzorowania-konforemne.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/differential_geometry_and_topology/11-tensor-metryczny-dlugosc-i-miara.tex",
    "chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex",
    "chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex"
]
EXPECTED = [
    "az1:ch:schwarz-disk",
    "az1:sec:schwarz-lemma",
    "az1:lem:schwarz",
    "az1:thm:schwarz-higher-order",
    "az1:sec:disk-automorphisms",
    "az1:def:disk-automorphisms",
    "az1:thm:disk-automorphism-classification",
    "az1:cor:disk-origin-stabilizer",
    "az1:sec:schwarz-pick",
    "az1:thm:schwarz-pick",
    "az1:sec:hyperbolic-disk",
    "az1:def:disk-hyperbolic-distances",
    "az1:thm:disk-hyperbolic-distance",
    "az1:thm:disk-pseudohyperbolic-metric",
    "az1:thm:disk-hyperbolic-completeness",
    "az1:thm:disk-hyperbolic-contraction",
    "az1:thm:disk-isometries",
    "az1:cor:disk-geodesic-automorphisms",
    "az1:sec:borel-caratheodory",
    "az1:thm:borel-caratheodory",
    "az1:cor:borel-caratheodory-boundary"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class SchwarzAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:20], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 19)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("26-") for p in inputs[:19]))
        self.assertNotIn("drafts/pl/complex_analysis_i/26-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-26")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-26")
        self.assertEqual(len(doc.labels), 21)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 43)
        self.assertEqual(len({ref.target for ref in qualified}), 26)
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
                self.assertEqual(result.owner.document_id, "AZ1-26")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
