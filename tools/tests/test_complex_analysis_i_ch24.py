"""AZ1-24: stable identity, twenty-eighth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/24-pojemnosc-logarytmiczna.tex"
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
    "chapters/pl/complex_analysis_i/22-teoria-potencjalu-plaskiego.tex",
    "chapters/pl/complex_analysis_i/23-ogolny-problem-dirichleta.tex"
]
EXTERNAL_DEPS = [
    "chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex",
    "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
    "chapters/pl/measure_theory/22-zbieznosc-miar-twierdzenie-portmanteau-i-zwartosc-prochorowa.tex",
    "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
    "chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex",
    "chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex",
    "chapters/pl/partial_differential_equations/19-pojemnosc-sobolewa-i-osobliwosci.tex",
    "chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex",
    "chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex",
    "chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex"
]
EXPECTED = [
    "az1:ch:logarithmic-capacity",
    "az1:sec:logarithmic-energy",
    "az1:def:logarithmic-energy",
    "az1:thm:energy-logarithmic-potential",
    "az1:thm:logarithmic-energy-lsc",
    "az1:def:logarithmic-capacity",
    "az1:thm:equilibrium-measure-existence",
    "az1:sec:mutual-energy",
    "az1:def:mutual-logarithmic-energy",
    "az1:lem:log-kernel-gaussian",
    "az1:lem:gaussian-energy-positive",
    "az1:thm:mutual-logarithmic-energy-finite",
    "az1:def:logarithmic-energy-difference",
    "az1:thm:logarithmic-energy-positive-zero-mass",
    "az1:thm:equilibrium-measure-uniqueness",
    "az1:sec:frostman",
    "az1:def:inner-logarithmic-capacity",
    "az1:thm:log-capacity-monotonicity",
    "az1:thm:finite-energy-ignores-zero-capacity",
    "az1:lem:mutual-energy-potential",
    "az1:thm:equilibrium-variational",
    "az1:lem:log-potential-maximum-support",
    "az1:thm:frostman-log-capacity",
    "az1:sec:polar-sets",
    "az1:def:polar-set",
    "az1:lem:potential-singular-set-zero-capacity",
    "az1:lem:polar-sum-potentials",
    "az1:thm:polar-local-potential",
    "az1:thm:polar-countable-union",
    "az1:thm:zero-capacity-compact-potential",
    "az1:thm:polar-sigma-compact-capacity-zero",
    "az1:sec:transfinite-diameter",
    "az1:def:fekete-configuration",
    "az1:thm:fekete-diameter-monotone",
    "az1:def:transfinite-diameter",
    "az1:thm:transfinite-diameter-capacity",
    "az1:sec:planar-wiener",
    "az1:def:green-energy-disk",
    "az1:def:green-energy-capacity",
    "az1:thm:green-log-capacity-comparison",
    "az1:thm:planar-condenser-normalization",
    "az1:lem:green-measure-energy-dual-norm",
    "az1:thm:green-dirichlet-capacity-equality",
    "az1:lem:wiener-capacity-functions",
    "az1:thm:planar-wiener-condition-equivalence",
    "az1:lem:disk-capacitary-potential",
    "az1:lem:continuous-capacitary-approximation",
    "az1:thm:planar-wiener",
    "az1:sec:zero-capacity-removability",
    "az1:lem:removability-local-compact",
    "az1:thm:zero-capacity-subharmonic-removability",
    "az1:thm:zero-capacity-harmonic-removability",
    "az1:thm:zero-capacity-holomorphic-removability"
]
EXPECTED_QUALIFIED = [
    "AZ1-22::az1:def:logarithmic-potential",
    "ME-20::thm:finite-metric-regular-20",
    "ME-20::def:radon-measure-20",
    "ME-12::thm:tonelli-12",
    "ME-22::def:narrow-measures-22",
    "ME-12::thm:fubini-12",
    "ME-08::thm:mct",
    "ME-22::lem:compact-prob-22",
    "ME-12::thm:product-measure-12",
    "ME-08::thm:dct",
    "AM2-12::ma2:thm:approx-stone-weierstrass",
    "ME-21::thm:compact-riesz-21",
    "AZ1-22::az1:thm:logarithmic-potential-usc",
    "ME-20::def:support-radon-20",
    "ME-20::thm:support-fullmass-20",
    "AZ1-19::az1:cor:harmonic-log-modulus",
    "AZ1-19::az1:thm:harmonic-mean-value",
    "AZ1-19::az1:thm:harmonic-continuous-means",
    "AZ1-19::az1:thm:harmonic-strong-maximum-minimum",
    "AZ1-21::az1:def:subharmonic",
    "AZ1-22::az1:thm:logarithmic-potential-subharmonic",
    "AZ1-22::az1:thm:logarithmic-potential-integrable",
    "AZ1-22::az1:thm:local-riesz-decomposition",
    "AZ1-23::az1:def:dirichlet-regular-point",
    "PDE-19::def:pde19-cap",
    "PDE-19::thm:pde19-wiener",
    "AZ1-22::az1:thm:disk-green-complex",
    "PDE-09::sec:pde9-zero",
    "PDE-19::lem:pde19-smooth",
    "PDE-19::thm:pde19-balls",
    "PDE-09::cor:pde9-Poincare-zero",
    "AZ1-21::az1:def:subharmonic-radial-regularization",
    "AZ1-21::az1:thm:subharmonic-regularization-monotone",
    "DT-01::lem:cutoffs17",
    "ME-08::thm:fatou",
    "FA-13::thm:projection-convex13",
    "AZ1-22::az1:lem:potential-positive-distribution-measure",
    "AZ1-21::az1:thm:subharmonic-disk-means",
    "AZ1-21::az1:thm:subharmonic-maximum",
    "AZ1-23::az1:def:perron-lower-family",
    "AZ1-23::az1:def:perron-envelope",
    "AZ1-23::az1:lem:perron-superharmonic-comparison",
    "AZ1-14::az1:thm:removable-singularity",
    "AZ1-21::az1:thm:subharmonic-removable-singularity",
    "PDE-19::thm:pde19-remove",
    "AZ1-21::az1:thm:subharmonic-operations",
    "AZ1-21::az1:thm:subharmonic-local-integrability",
    "AZ1-21::az1:thm:subharmonic-upper-envelope",
    "AZ1-21::az1:thm:subharmonic-distributional-representative",
    "AZ1-21::az1:cor:subharmonic-both-signs",
    "AZ1-19::az1:cor:holomorphic-harmonic-components",
    "AZ1-02::az1:thm:cauchy-riemann",
    "AZ1-02::az1:cor:cr-continuous-partials"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class LogarithmicCapacityAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:28], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 27)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertFalse(any(Path(p).name.startswith("24-") for p in inputs[:27]))
        self.assertNotIn("drafts/pl/complex_analysis_i/24-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-24")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-24")
        self.assertEqual(len(doc.labels), 53)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 105)
        self.assertEqual(len({ref.target for ref in qualified}), 53)
        self.assertEqual({ref.target for ref in qualified}, set(EXPECTED_QUALIFIED))
        self.assertEqual(len(local), 84)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-24")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
