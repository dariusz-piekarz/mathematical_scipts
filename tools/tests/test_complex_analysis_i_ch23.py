"""AZ1-23: stable identity, twenty-seventh printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/23-ogolny-problem-dirichleta.tex"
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
    "chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex",
    "chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex",
    "chapters/pl/complex_analysis_i/22-teoria-potencjalu-plaskiego.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
    "chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex",
    "chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex",
    "chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex",
    "chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex",
    "chapters/pl/partial_differential_equations/19-pojemnosc-sobolewa-i-osobliwosci.tex"
]
EXPECTED = [
    "az1:ch:general-dirichlet",
    "az1:sec:perron-families",
    "az1:def:general-dirichlet",
    "az1:def:perron-lower-family",
    "az1:lem:perron-family-bounds",
    "az1:def:perron-envelope",
    "az1:def:perron-harmonic-lift",
    "az1:lem:perron-lift",
    "az1:sec:perron-harmonicity",
    "az1:thm:perron-harmonic",
    "az1:sec:dirichlet-barriers",
    "az1:def:dirichlet-superharmonic",
    "az1:lem:perron-superharmonic-comparison",
    "az1:def:dirichlet-regular-point",
    "az1:def:dirichlet-barrier",
    "az1:thm:dirichlet-barrier-regularity",
    "az1:cor:dirichlet-exterior-disk",
    "az1:thm:regular-domain-dirichlet",
    "az1:sec:regular-domain-harmonic-measure",
    "az1:def:dirichlet-solution-operator",
    "az1:thm:dirichlet-solution-operator",
    "az1:thm:regular-domain-harmonic-measure",
    "az1:thm:regular-domain-harmonic-measure-harnack",
    "az1:thm:regular-domain-harmonic-measure-continuity",
    "az1:sec:regular-domain-green",
    "az1:def:regular-domain-green",
    "az1:thm:regular-domain-green",
    "az1:thm:regular-domain-green-continuity",
    "az1:thm:regular-domain-green-representation"
]
EXPECTED_QUALIFIED = [
    "AZ1-21::az1:thm:subharmonic-log-modulus",
    "AZ1-19::az1:def:harmonic-function",
    "AZ1-21::az1:def:subharmonic",
    "AZ1-19::az1:cor:harmonic-dirichlet-uniqueness",
    "AZ1-21::az1:thm:subharmonic-maximum",
    "AZ1-21::az1:thm:subharmonic-operations",
    "AZ1-20::az1:thm:disk-dirichlet",
    "AZ1-21::az1:thm:subharmonic-comparison",
    "AZ1-19::az1:thm:harmonic-mean-value",
    "AZ1-19::az1:cor:harmonic-boundary-extrema",
    "AZ1-20::az1:thm:harnack-monotone",
    "AZ1-19::az1:thm:harmonic-strong-maximum-minimum",
    "PDE-19::prop:pde19-exterior-ball",
    "AZ1-19::az1:cor:harmonic-log-modulus",
    "ME-20::def:radon-measure-20",
    "ME-20::lem:radon-sigmafinite-inner-20",
    "ME-21::thm:compact-riesz-21",
    "AZ1-20::az1:cor:harmonic-harnack-compact",
    "ME-08::thm:dct",
    "AZ1-22::az1:thm:disk-harmonic-measure-properties",
    "PDE-07::def:pde7-distribution",
    "PDE-07::ex:pde7-regular",
    "PDE-07::thm:pde7-local-order",
    "PDE-07::thm:pde7-laplace",
    "PDE-03::def:pde3-green",
    "AZ1-22::az1:thm:disk-green-complex",
    "PDE-07::thm:pde7-weyl",
    "PDE-07::prop:pde7-injective",
    "ME-20::thm:finite-metric-regular-20",
    "AZ1-22::az1:thm:logarithmic-potential-laplacian",
    "AZ1-22::az1:def:logarithmic-potential",
    "ME-12::thm:tonelli-12",
    "ME-12::thm:fubini-12"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class GeneralDirichletAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:27], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 26)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("23-") for p in inputs[:26]))
        self.assertNotIn("drafts/pl/complex_analysis_i/23-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-23")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-23")
        self.assertEqual(len(doc.labels), 29)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 50)
        self.assertEqual(len({ref.target for ref in qualified}), 33)
        self.assertEqual({ref.target for ref in qualified}, set(EXPECTED_QUALIFIED))
        self.assertEqual(len(local), 43)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-23")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
