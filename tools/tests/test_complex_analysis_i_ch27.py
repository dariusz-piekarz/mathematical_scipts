"""AZ1-27: stable identity, twenty-first printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/27-rodziny-normalne.tex"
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
    "chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/general_topology/12-przestrzenie-jednostajne.tex",
    "chapters/pl/general_topology/14-zwartosc-lokalna.tex",
    "chapters/pl/general_topology/18-przestrzenie-odwzorowan-i-topologia-zwarto-otwarta.tex",
    "chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex",
    "chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex"
]
EXPECTED = [
    "az1:ch:normal-families",
    "az1:sec:normal-families",
    "az1:def:normal-holomorphic-family",
    "az1:def:locally-bounded-equicontinuous",
    "az1:prop:normal-relative-compactness",
    "az1:sec:montel-holomorphic",
    "az1:thm:montel-holomorphic",
    "az1:sec:vitali",
    "az1:thm:vitali",
    "az1:cor:vitali-pointwise",
    "az1:thm:baire-holomorphic-families",
    "az1:cor:baire-pointwise-limit",
    "az1:sec:spherical-normality",
    "az1:def:spherical-normal-family",
    "az1:thm:spherical-holomorphic-limit",
    "az1:thm:spherical-equicontinuity",
    "az1:sec:marty",
    "az1:def:spherical-derivative",
    "az1:prop:spherical-derivative-metric",
    "az1:lem:spherical-derivative-segment",
    "az1:lem:spherical-derivative-convergence",
    "az1:thm:marty",
    "az1:sec:zalcman",
    "az1:prop:spherical-rescaling",
    "az1:thm:zalcman"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class NormalFamiliesAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:21], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 20)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("27-") for p in inputs[:20]))
        self.assertNotIn("drafts/pl/complex_analysis_i/27-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-27")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-27")
        self.assertEqual(len(doc.labels), 25)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 46)
        self.assertEqual(len({ref.target for ref in qualified}), 28)
        self.assertEqual(len(local), 27)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-27")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
