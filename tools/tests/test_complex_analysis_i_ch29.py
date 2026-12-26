"""AZ1-29: stable identity, twenty-ninth printed chapter, scoped acceptance."""
from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex"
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
  "chapters/pl/complex_analysis_i/23-ogolny-problem-dirichleta.tex",
  "chapters/pl/complex_analysis_i/24-pojemnosc-logarytmiczna.tex"
]
EXTERNAL_DEPS = ["chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex", "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex"]
EXPECTED = [
  "az1:ch:boundary-behavior",
  "az1:sec:schwarz-reflection",
  "az1:lem:holomorphic-gluing-diameter",
  "az1:thm:schwarz-reflection",
  "az1:cor:schwarz-reflection-affine-lines",
  "az1:sec:caratheodory-boundary-extension",
  "az1:def:jordan-domain",
  "az1:lem:jordan-closed-disk-model",
  "az1:lem:disk-outside-boundary-cap",
  "az1:lem:small-boundary-arcs",
  "az1:thm:jordan-continuous-extension",
  "az1:lem:jordan-boundary-fibers",
  "az1:thm:caratheodory-jordan",
  "az1:sec:prime-ends",
  "az1:def:crosscut",
  "az1:lem:prime-radial-limits",
  "az1:lem:prime-small-preimages",
  "az1:lem:prime-crosscut-preimage",
  "az1:lem:crosscut-separation",
  "az1:def:null-chain",
  "az1:lem:prime-chain-escapes",
  "az1:def:prime-end",
  "az1:lem:prime-chain-equivalence",
  "az1:def:prime-end-impression",
  "az1:lem:prime-end-impression",
  "az1:def:prime-end-topology",
  "az1:lem:prime-end-neighborhoods",
  "az1:thm:prime-end-impression-sequences",
  "az1:lem:prime-end-basepoint",
  "az1:lem:prime-chain-existence",
  "az1:lem:prime-chain-disk-point",
  "az1:thm:caratheodory-prime-ends",
  "az1:cor:prime-end-cluster-set",
  "az1:cor:prime-ends-jordan",
  "az1:sec:kernel-convergence",
  "az1:def:caratheodory-kernel",
  "az1:lem:kernel-compact-characterization",
  "az1:def:kernel-normalized-maps",
  "az1:lem:kernel-normality-omitted",
  "az1:lem:kernel-limit-image",
  "az1:thm:caratheodory-kernel-convergence",
  "az1:cor:kernel-inverse-convergence",
  "az1:sec:schwarz-christoffel",
  "az1:def:jordan-polygon",
  "az1:lem:polygon-local-sector",
  "az1:lem:polygon-half-plane-map",
  "az1:lem:sc-reflected-derivative",
  "az1:lem:sc-corner-factorization",
  "az1:thm:schwarz-christoffel",
  "az1:cor:sc-side-integrals"
]
EXPECTED_QUALIFIED = [
  "AZ1-08::az1:thm:morera",
  "AZ1-28::az1:thm:riemann-mapping",
  "AZ1-06::az1:thm:cauchy-goursat-triangle",
  "AZ1-09::az1:thm:identity-principle",
  "AM2-30::ma2:thm:multiple-change",
  "AM2-30::ma2:eq:multiple-polar",
  "AM2-30::ma2:thm:multiple-tonelli",
  "AZ1-19::az1:cor:harmonic-log-modulus",
  "AZ1-19::az1:thm:harmonic-mean-value",
  "ME-08::thm:fatou",
  "ME-08::thm:dct",
  "AZ1-27::az1:def:spherical-normal-family",
  "AZ1-27::az1:thm:spherical-holomorphic-limit",
  "AZ1-27::az1:thm:zalcman",
  "AZ1-11::az1:thm:hurwitz-zero-free",
  "AZ1-11::az1:cor:hurwitz-injective",
  "AZ1-10::az1:thm:liouville",
  "AZ1-14::az1:thm:casorati-weierstrass",
  "AZ1-10::az1:thm:open-mapping",
  "AZ1-11::az1:thm:weierstrass-holomorphic-limit",
  "AZ1-26::az1:lem:schwarz",
  "AZ1-25::az1:thm:biholomorphism-characterization",
  "AZ1-17::az1:thm:rouche",
  "AZ1-27::az1:thm:montel-holomorphic",
  "AZ1-10::az1:thm:maximum-modulus",
  "AZ1-09::az1:thm:taylor-disk",
  "AZ1-25::az1:thm:sector-power-biholomorphism"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class BoundaryBehaviorAcceptance(unittest.TestCase):
    def test_book_order_and_stable_id(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:29], DEPS + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.index(CHAPTER), 28)
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertNotIn("drafts/pl/complex_analysis_i/29-", source)
        self.assertEqual(parse(CHAPTER).id, "AZ1-29")

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS + EXTERNAL_DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-29")
        self.assertEqual(len(doc.labels), 50)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 50)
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
                self.assertEqual(result.owner.document_id, "AZ1-29")
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
