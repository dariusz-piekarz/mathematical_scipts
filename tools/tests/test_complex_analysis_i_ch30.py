"""AZ1-30: identity, display order, exact reference and label regression."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex"
PRIOR = [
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
  "chapters/pl/complex_analysis_i/23-ogolny-problem-dirichleta.tex",
  "chapters/pl/complex_analysis_i/24-pojemnosc-logarytmiczna.tex",
  "chapters/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex"
]
EXTERNAL = [
  "chapters/pl/algebraic_topology/23-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex",
  "chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex",
  "chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex",
  "chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex",
  "chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex",
  "chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex",
  "chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex"
]
LABELS = [
  "az1:ch:proper-maps-multiply-connected",
  "az1:sec:proper-maps-degree",
  "az1:def:proper-map",
  "az1:lem:proper-sequence-characterization",
  "az1:lem:proper-map-closed",
  "az1:thm:proper-holomorphic-finite-fibers",
  "az1:def:proper-map-multiplicity",
  "az1:thm:proper-map-constant-degree",
  "az1:def:proper-map-degree",
  "az1:cor:proper-map-regular-fiber",
  "az1:cor:proper-map-degree-one",
  "az1:sec:finite-blaschke-products",
  "az1:lem:disk-proper-boundary-modulus",
  "az1:def:finite-blaschke-product",
  "az1:thm:finite-blaschke-proper",
  "az1:lem:disk-zero-free-unit-boundary",
  "az1:thm:proper-disk-blaschke-classification",
  "az1:sec:doubly-connected-modulus",
  "az1:def:doubly-connected-domain",
  "az1:lem:annulus-proper-end-moduli",
  "az1:thm:proper-annulus-maps",
  "az1:cor:finite-annulus-equivalence",
  "az1:thm:annulus-distinct-types",
  "az1:def:annulus-conformal-modulus",
  "az1:thm:doubly-connected-point-components",
  "az1:lem:doubly-connected-disk-reduction",
  "az1:lem:doubly-connected-harmonic-separator",
  "az1:thm:doubly-connected-uniformization",
  "az1:cor:doubly-connected-classification",
  "az1:sec:ahlfors-function",
  "az1:def:ahlfors-extremal",
  "az1:lem:ahlfors-positive",
  "az1:thm:ahlfors-existence",
  "az1:thm:ahlfors-uniqueness",
  "az1:cor:ahlfors-unnormalized-family",
  "az1:thm:ahlfors-conformal-covariance",
  "az1:cor:ahlfors-riemann-map",
  "az1:cor:ahlfors-puncture",
  "az1:lem:analytic-boundary-reduction",
  "az1:lem:ahlfors-analytic-collars",
  "az1:lem:ahlfors-collar-measure",
  "az1:lem:ahlfors-boundary-measure-representation",
  "az1:lem:ahlfors-period-constraints",
  "az1:lem:ahlfors-extreme-measure",
  "az1:thm:ahlfors-analytic-boundary",
  "az1:thm:ahlfors-mapping",
  "az1:sec:koebe-circle-domains",
  "az1:def:finite-circle-domain",
  "az1:lem:koebe-end-correspondence",
  "az1:lem:koebe-fill-points",
  "az1:lem:koebe-normalized-compactness",
  "az1:thm:koebe-circle-rigidity",
  "az1:def:horizontal-slit-domain",
  "az1:lem:koebe-horizontal-slit",
  "az1:lem:koebe-invariance-of-domain",
  "az1:lem:koebe-configuration-continuity",
  "az1:lem:koebe-configuration-surjectivity",
  "az1:thm:koebe-circle-domain",
  "az1:rem:koebe-finite-connectivity"
]
QUALIFIED = [
  "AZ1-09::az1:def:zero-multiplicity",
  "AZ1-01::az1:def:domain",
  "TOP-23::prop:compact-proper-v11",
  "AZ1-10::az1:thm:open-mapping",
  "AZ1-09::az1:cor:isolated-zeros",
  "AZ1-09::az1:cor:zero-multiplicity-characterization",
  "AZ1-17::az1:cor:rouche-disc",
  "AZ1-25::az1:thm:biholomorphism-characterization",
  "AZ1-26::az1:thm:disk-automorphism-classification",
  "AZ1-10::az1:cor:maximum-modulus-boundary",
  "AZ1-10::az1:thm:maximum-modulus",
  "AZ1-01::az1:sec:chordal",
  "AZ1-13::az1:def:laurent-annulus",
  "AZ1-19::az1:cor:harmonic-log-modulus",
  "AZ1-19::az1:cor:harmonic-dirichlet-uniqueness",
  "AZ1-14::az1:thm:removable-singularity",
  "AZ1-10::az1:thm:liouville",
  "AZ1-04::az1:def:mobius",
  "AZ1-07::az1:thm:simply-connected-analytic-criteria",
  "AZ1-28::az1:cor:riemann-simple-connectivity",
  "AZ1-28::az1:thm:riemann-mapping",
  "AZ1-01::az1:def:chordal",
  "AZ1-23::az1:def:perron-envelope",
  "AZ1-23::az1:thm:perron-harmonic",
  "AZ1-23::az1:lem:perron-superharmonic-comparison",
  "AZ1-21::az1:thm:subharmonic-classical-laplacian",
  "AZ1-19::az1:thm:harmonic-strong-maximum-minimum",
  "AZ1-19::az1:prop:harmonic-complex-derivative",
  "AZ1-19::az1:prop:harmonic-holomorphic-composition",
  "AZ1-17::az1:thm:argument-principle",
  "AZ1-07::az1:thm:winding-local-constancy",
  "AZ1-07::az1:def:contour-cycle",
  "AZ1-07::az1:thm:global-cauchy",
  "AZ1-01::az1:lem:polygonal-domain",
  "AZ1-07::az1:thm:winding-homotopy",
  "AZ1-09::az1:cor:taylor-coefficient-estimates",
  "AZ1-27::az1:thm:montel-holomorphic",
  "AZ1-11::az1:thm:weierstrass-holomorphic-limit",
  "AZ1-26::az1:lem:schwarz",
  "AZ1-29::az1:def:jordan-domain",
  "AZ1-23::az1:def:dirichlet-regular-point",
  "AZ1-25::az1:cor:biholomorphism-onto-image",
  "AZ1-23::az1:cor:dirichlet-exterior-disk",
  "HA-03::thm:dt-series-fejer",
  "ME-21::thm:compact-riesz-21",
  "AZ1-23::az1:thm:regular-domain-green-representation",
  "PDE-07::thm:pde7-weyl",
  "AZ1-07::az1:lem:separating-cycle",
  "AZ1-07::az1:lem:cycle-decomposition",
  "AZ1-25::az1:cor:local-biholomorphism",
  "AZ1-25::az1:def:sphere-conformal",
  "AZ1-04::az1:thm:mobius-generalized-circles",
  "AZ1-07::az1:prop:complex-green",
  "ME-13::thm:change-variables-13",
  "AZ1-04::az1:thm:mobius-three-points",
  "AZ1-23::az1:thm:regular-domain-dirichlet",
  "AM2-40::ma2:cor:green-identities",
  "TOP-11::thm:alexander-v4"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class ProperMapsAcceptance(unittest.TestCase):
    def test_book_order_and_identity(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        book = next(b for b in books if b["id"] == "complex_analysis_i")
        self.assertEqual(book["chapters"][:30], PRIOR + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 29)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertNotIn("drafts/pl/complex_analysis_i/30-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-30")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + PRIOR + EXTERNAL]
        doc = docs[0]
        self.assertEqual(len(doc.labels), 59)
        self.assertEqual({label.name for label in doc.labels}, set(LABELS))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 110)
        self.assertEqual({ref.target for ref in qualified}, set(QUALIFIED))
        self.assertEqual(len(local), 74)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-30")
        for d in docs[1:]:
            self.assertFalse(set(LABELS) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
