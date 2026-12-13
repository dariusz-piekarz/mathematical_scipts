"""AZ1-20: stable identity, twenty-fourth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex"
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
    "chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex",
    "chapters/pl/complex_analysis_i/27-rodziny-normalne.tex",
    "chapters/pl/complex_analysis_i/28-twierdzenie-riemanna-o-odwzorowaniu.tex",
    "chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex",
    "chapters/pl/partial_differential_equations/14-zasady-maksimum-i-teoria-potencjalu.tex",
    "chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex",
    "chapters/pl/harmonic_analysis/20-przestrzenie-hardyego.tex",
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex",
    "chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex"
]
EXPECTED = [
    "az1:ch:poisson-dirichlet",
    "az1:sec:disk-poisson-kernel",
    "az1:def:disk-poisson-kernel",
    "az1:prop:disk-poisson-properties",
    "az1:thm:disk-poisson-representation",
    "az1:sec:disk-dirichlet-schwarz",
    "az1:def:disk-poisson-schwarz-integrals",
    "az1:thm:disk-poisson-schwarz-regularity",
    "az1:thm:disk-poisson-boundary-limit",
    "az1:thm:disk-dirichlet",
    "az1:thm:schwarz-integral-formula",
    "az1:cor:disk-poisson-fourier",
    "az1:sec:half-plane-dirichlet",
    "az1:def:half-plane-poisson",
    "az1:prop:half-plane-cayley-poisson",
    "az1:thm:half-plane-poisson",
    "az1:thm:half-plane-dirichlet",
    "az1:sec:harmonic-limits-compactness",
    "az1:thm:harmonic-local-uniform-limit",
    "az1:thm:harmonic-montel",
    "az1:sec:harnack",
    "az1:thm:disk-harnack",
    "az1:cor:harmonic-harnack-compact",
    "az1:thm:harnack-monotone"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class PoissonDirichletAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:24], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 23)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("20-") for p in inputs[:23]))
        self.assertNotIn("drafts/pl/complex_analysis_i/20-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-20")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-20")
        self.assertEqual(len(doc.labels), 24)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 29)
        self.assertEqual(len({ref.target for ref in qualified}), 24)
        self.assertIn("AZ1-19::az1:thm:harmonic-mean-value",
                      {ref.target for ref in qualified})
        self.assertEqual(len(local), 16)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-20")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
