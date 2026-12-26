"""AZ1-33: identity, display order, exact references and manifest regression."""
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

CHAPTER = "chapters/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex"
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
  "chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex"
]
EXTERNAL = [
  "chapters/pl/differential_algebra/05-rozszerzenia-picarda-vessiota-i-rozniczkowa-teoria-galois.tex",
  "chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex"
]
LABELS = [
  "az1:ch:holomorphic-ode",
  "az1:sec:holomorphic-ivp",
  "az1:def:holomorphic-ivp",
  "az1:thm:holomorphic-ivp",
  "az1:sec:ode-parameters",
  "az1:lem:ode-separate-holomorphy",
  "az1:thm:ode-holomorphic-dependence",
  "az1:sec:linear-ode",
  "az1:def:holomorphic-linear-system",
  "az1:thm:local-fundamental-matrix",
  "az1:prop:fundamental-matrix-change",
  "az1:thm:ode-variation-constants",
  "az1:sec:ode-continuation",
  "az1:lem:linear-ode-disk",
  "az1:thm:linear-ode-continuation",
  "az1:cor:linear-ode-simply-connected",
  "az1:def:linear-ode-monodromy",
  "az1:prop:linear-ode-monodromy",
  "az1:sec:ode-frobenius",
  "az1:def:ode-regular-singular",
  "az1:eq:ode-frobenius",
  "az1:thm:frobenius-series",
  "az1:cor:frobenius-nonresonant",
  "az1:thm:frobenius-resonant",
  "az1:cor:frobenius-monodromy"
]
QUALIFIED = [
  "AZ1-09::az1:thm:holomorphic-analytic",
  "AZ1-11::az1:thm:weierstrass-holomorphic-limit",
  "AZ1-11::az1:thm:holomorphic-parameter-integral",
  "AZ1-08::az1:thm:cauchy-integral-disk",
  "AZ1-09::az1:thm:identity-principle",
  "DA-05::aa:def:pv-fundamental",
  "DA-05::aa:st:pv-abel-determinant",
  "AZ1-15::az1:thm:meromorphic-field",
  "AZ1-15::az1:thm:meromorphic-derivative",
  "AZ1-32::az1:def:continuation-along-path",
  "AZ1-32::az1:thm:path-continuation-uniqueness",
  "AZ1-32::az1:thm:homotopy-continuation",
  "AZ1-32::az1:thm:monodromy",
  "AZ1-32::az1:prop:continuation-operations",
  "TOP-04::thm:grupa-podstawowa",
  "AZ1-03::ma2:thm:principal-log",
  "AZ1-03::ma2:thm:log-derivative",
  "AZ1-08::az1:thm:cauchy-estimates"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class HolomorphicODEAcceptance(unittest.TestCase):
    def test_book_order_and_identity(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        book = next(b for b in books if b["id"] == "complex_analysis_i")
        self.assertEqual(book["chapters"][:33], PRIOR + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertEqual(parse(CHAPTER).id, "AZ1-33")
        self.assertFalse((ROOT / "drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex").exists())

    def test_manifest(self):
        manifest = json.loads((ROOT / "catalog/complex_analysis_i_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([x["path"] for x in manifest["chapters"]][:33], PRIOR + [CHAPTER])
        entry = manifest["chapters"][32]
        data = (ROOT / CHAPTER).read_bytes()
        self.assertEqual(entry["size_bytes"], len(data))
        self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + PRIOR + EXTERNAL]
        doc = docs[0]
        self.assertEqual(len(doc.labels), 25)
        self.assertEqual({label.name for label in doc.labels}, set(LABELS))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 28)
        self.assertEqual({ref.target for ref in qualified}, set(QUALIFIED))
        self.assertEqual(len(local), 45)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-33")
        for d in docs[1:]:
            self.assertFalse(set(LABELS) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
