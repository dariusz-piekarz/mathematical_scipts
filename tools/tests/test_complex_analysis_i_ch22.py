"""AZ1-22: stable identity, twenty-sixth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/22-teoria-potencjalu-plaskiego.tex"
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
    "chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex",
    "chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex",
    "chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex",
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex",
    "chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex",
    "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
    "chapters/pl/partial_differential_equations/03-rownania-laplace-a-i-poissona.tex",
    "chapters/pl/partial_differential_equations/14-zasady-maksimum-i-teoria-potencjalu.tex"
]
EXPECTED = [
    "az1:ch:planar-potential-theory",
    "az1:sec:potential-riesz-measure",
    "az1:lem:potential-positive-distribution-measure",
    "az1:thm:potential-riesz-measure",
    "az1:sec:logarithmic-potential",
    "az1:def:logarithmic-potential",
    "az1:thm:logarithmic-potential-usc",
    "az1:thm:logarithmic-potential-integrable",
    "az1:thm:logarithmic-potential-subharmonic",
    "az1:thm:logarithmic-potential-laplacian",
    "az1:sec:local-riesz-decomposition",
    "az1:thm:local-riesz-decomposition",
    "az1:sec:disk-green",
    "az1:thm:disk-green-complex",
    "az1:lem:disk-poisson-log",
    "az1:thm:local-poisson-green",
    "az1:sec:disk-harmonic-measure",
    "az1:def:disk-harmonic-measure",
    "az1:thm:disk-harmonic-measure-properties",
    "az1:thm:disk-harmonic-measure-integral",
    "az1:thm:disk-harmonic-measure-green"
]

EXPECTED_QUALIFIED = [
    "AZ1-21::az1:def:subharmonic",
    "AZ1-19::az1:def:harmonic-function",
    "ME-20::def:radon-measure-20",
    "PDE-07::def:pde7-distribution",
    "DT-01::lem:cutoffs17",
    "AZ1-21::az1:def:subharmonic-radial-regularization",
    "ME-08::thm:dct",
    "ME-21::thm:riesz-positive-21",
    "AZ1-21::az1:def:subharmonic-distributional-laplacian",
    "PDE-07::thm:pde7-local-order",
    "AZ1-21::az1:thm:subharmonic-local-integrability",
    "AZ1-21::az1:thm:subharmonic-positive-distribution",
    "ME-08::thm:mct",
    "ME-13::eq:polar-13",
    "ME-12::thm:tonelli-12",
    "AZ1-21::az1:thm:subharmonic-log-modulus",
    "AZ1-21::az1:thm:subharmonic-comparison",
    "ME-12::thm:fubini-12",
    "PDE-07::ex:pde7-regular",
    "PDE-07::thm:pde7-laplace",
    "ME-20::thm:finite-metric-regular-20",
    "PDE-07::thm:pde7-weyl",
    "PDE-07::eq:pde7-regular",
    "PDE-07::prop:pde7-injective",
    "AZ1-21::az1:cor:subharmonic-both-signs",
    "AZ1-21::az1:thm:subharmonic-operations",
    "AZ1-21::az1:thm:subharmonic-distributional-representative",
    "PDE-03::def:pde3-green",
    "PDE-03::prop:pde3-ball-green",
    "AZ1-19::az1:cor:harmonic-log-modulus",
    "AZ1-20::az1:thm:disk-poisson-representation",
    "AZ1-19::az1:thm:harmonic-mean-value",
    "AZ1-20::az1:thm:disk-dirichlet",
    "AZ1-19::az1:prop:harmonic-holomorphic-composition",
    "AZ1-20::az1:def:disk-poisson-kernel",
    "AZ1-20::az1:prop:disk-poisson-properties",
    "AZ1-19::az1:thm:harmonic-continuous-means",
    "PDE-14::lem:pde14-green-ball"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class PotentialTheoryAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:26], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 25)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("22-") for p in inputs[:25]))
        self.assertNotIn("drafts/pl/complex_analysis_i/22-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-22")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-22")
        self.assertEqual(len(doc.labels), 21)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 60)
        self.assertEqual(len({ref.target for ref in qualified}), 38)
        self.assertEqual({ref.target for ref in qualified}, set(EXPECTED_QUALIFIED))
        self.assertEqual(len(local), 29)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-22")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
