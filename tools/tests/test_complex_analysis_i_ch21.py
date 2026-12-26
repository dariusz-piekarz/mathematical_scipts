"""AZ1-21: stable identity, twenty-fifth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex"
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
    "chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex",
    "chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex",
    "chapters/pl/partial_differential_equations/14-zasady-maksimum-i-teoria-potencjalu.tex",
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
    "chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex"
]
EXPECTED = [
    "az1:ch:subharmonic-functions",
    "az1:sec:subharmonic-comparison",
    "az1:def:subharmonic",
    "az1:thm:subharmonic-comparison",
    "az1:thm:subharmonic-maximum",
    "az1:cor:subharmonic-both-signs",
    "az1:sec:subharmonic-operations",
    "az1:thm:subharmonic-local-integrability",
    "az1:thm:subharmonic-operations",
    "az1:thm:subharmonic-log-modulus",
    "az1:thm:subharmonic-decreasing-limit",
    "az1:thm:subharmonic-convex-composition",
    "az1:cor:subharmonic-modulus-power",
    "az1:thm:subharmonic-upper-envelope",
    "az1:sec:subharmonic-regularization",
    "az1:thm:subharmonic-circle-means-monotone",
    "az1:thm:subharmonic-disk-means",
    "az1:def:subharmonic-radial-regularization",
    "az1:thm:subharmonic-smooth-regularization",
    "az1:thm:subharmonic-regularization-monotone",
    "az1:thm:subharmonic-regularization-l1",
    "az1:sec:subharmonic-distributional",
    "az1:thm:subharmonic-classical-laplacian",
    "az1:def:subharmonic-distributional-laplacian",
    "az1:thm:subharmonic-positive-distribution",
    "az1:lem:subharmonic-distributional-regularizations",
    "az1:thm:subharmonic-distributional-representative",
    "az1:sec:subharmonic-removability-composition",
    "az1:thm:subharmonic-removable-singularity",
    "az1:lem:subharmonic-holomorphic-laplacian",
    "az1:thm:subharmonic-holomorphic-composition"
]

EXPECTED_QUALIFIED = [
    "PDE-14::thm:pde14-sub-mean",
    "AZ1-19::az1:def:harmonic-function",
    "AZ1-19::az1:thm:harmonic-mean-value",
    "AZ1-20::az1:thm:disk-dirichlet",
    "ME-08::thm:mct",
    "AZ1-19::az1:thm:harmonic-continuous-means",
    "ME-13::eq:polar-13",
    "ME-12::thm:tonelli-12",
    "AZ1-19::az1:cor:harmonic-log-modulus",
    "ME-08::thm:fatou",
    "PDE-07::sec:pde7-tests",
    "PDE-07::thm:pde7-mollify",
    "PDE-07::def:pde7-test",
    "PDE-07::def:pde7-distribution",
    "PDE-07::eq:pde7-regular",
    "ME-12::thm:fubini-12",
    "PDE-07::thm:pde7-approx-id",
    "PDE-07::def:pde7-derivative",
    "AZ1-19::az1:prop:harmonic-holomorphic-composition",
    "AZ1-10::az1:thm:open-mapping"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class SubharmonicAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:25], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 24)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("21-") for p in inputs[:24]))
        self.assertNotIn("drafts/pl/complex_analysis_i/21-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-21")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-21")
        self.assertEqual(len(doc.labels), 31)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 33)
        self.assertEqual(len({ref.target for ref in qualified}), 20)
        self.assertEqual({ref.target for ref in qualified}, set(EXPECTED_QUALIFIED))
        self.assertEqual(len(local), 52)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-21")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
