"""AZ1-38: identity, display order, exact references and manifest regression."""
from pathlib import Path
import hashlib
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/38-funkcje-calkowite.tex"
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
  "chapters/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex",
  "chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex",
  "chapters/pl/complex_analysis_i/31-funkcje-jednolistne.tex",
  "chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex",
  "chapters/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex",
  "chapters/pl/complex_analysis_i/34-pochodna-schwarza.tex",
  "chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex",
  "chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex",
  "chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex"
]
EXTERNAL = []
LABELS = [
  "az1:ch:entire-functions",
  "az1:thm:poisson-jensen",
  "az1:cor:jensen-formula",
  "az1:cor:jensen-zero-at-origin",
  "az1:lem:boundary-log-poisson",
  "az1:thm:jensen-boundary-zeros",
  "az1:def:entire-zero-count",
  "az1:cor:integrated-zero-count",
  "az1:def:entire-maximum-modulus",
  "az1:prop:maximum-zero-bound",
  "az1:def:entire-growth-order",
  "az1:prop:order-growth-threshold",
  "az1:def:entire-growth-type",
  "az1:prop:type-growth-threshold",
  "az1:ex:polynomial-order-zero",
  "az1:ex:exponential-monomial-type",
  "az1:def:zero-convergence-exponent",
  "az1:thm:zero-exponent-counting",
  "az1:cor:zero-exponent-order",
  "az1:def:admissible-product-genus",
  "az1:prop:canonical-genus-choice",
  "az1:lem:primary-factor-global-growth",
  "az1:thm:canonical-product-growth-order",
  "az1:lem:hadamard-minimum-circle",
  "az1:lem:hadamard-real-coefficients",
  "az1:thm:hadamard-factorization"
]
QUALIFIED = [
  "AZ1-10::az1:def:entire-function",
  "AZ1-09::az1:def:zero-multiplicity",
  "AZ1-09::az1:cor:isolated-zeros",
  "AZ1-09::az1:cor:zero-multiplicity-characterization",
  "AZ1-19::az1:cor:harmonic-log-modulus",
  "AZ1-20::az1:thm:disk-poisson-representation",
  "AZ1-10::az1:cor:maximum-modulus-boundary",
  "AZ1-10::az1:thm:liouville",
  "AZ1-36::az1:def:weierstrass-primary-factor",
  "AZ1-36::az1:thm:canonical-product-convergence",
  "AZ1-36::az1:lem:weierstrass-primary-estimate",
  "AZ1-09::az1:cor:taylor-domain-radius",
  "AZ1-36::az1:def:effective-zero-divisor",
  "AZ1-36::az1:thm:weierstrass-factorization",
  "AZ1-03::ma2:thm:complex-exp"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class EntireFunctionsAcceptance(unittest.TestCase):
    def test_book_order_and_identity(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        book = next(b for b in books if b["id"] == "complex_analysis_i")
        self.assertEqual(book["chapters"][:38], PRIOR + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertEqual(parse(CHAPTER).id, "AZ1-38")
        self.assertFalse((ROOT / "drafts/pl/complex_analysis_i/38-funkcje-calkowite.tex").exists())

    def test_manifest(self):
        manifest = json.loads((ROOT / "catalog/complex_analysis_i_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([x["path"] for x in manifest["chapters"]][:38], PRIOR + [CHAPTER])
        entry = manifest["chapters"][37]
        data = (ROOT / CHAPTER).read_bytes()
        self.assertEqual(entry["size_bytes"], len(data))
        self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + PRIOR + EXTERNAL]
        doc = docs[0]
        self.assertEqual(len(doc.labels), 26)
        self.assertEqual({label.name for label in doc.labels}, set(LABELS))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 16)
        self.assertEqual({ref.target for ref in qualified}, set(QUALIFIED))
        self.assertEqual(len(local), 39)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-38")
        for d in docs[1:]:
            self.assertFalse(set(LABELS) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
