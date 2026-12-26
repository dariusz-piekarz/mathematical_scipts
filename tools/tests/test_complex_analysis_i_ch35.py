"""AZ1-35: identity, display order, exact references and manifest regression."""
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

CHAPTER = "chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex"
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
  "chapters/pl/complex_analysis_i/34-pochodna-schwarza.tex"
]
EXTERNAL = [
  "chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex",
  "chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex",
  "chapters/pl/general_topology/05-aksjomaty-oddzielania.tex",
  "chapters/pl/general_topology/08-spojnosc.tex",
  "chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex"
]
LABELS = [
  "az1:ch:holomorphic-approximation",
  "az1:def:approximation-algebras",
  "az1:lem:approximation-inclusions",
  "az1:lem:runge-cauchy-kernels",
  "az1:thm:runge-prescribed-poles",
  "az1:cor:runge-polynomial",
  "az1:thm:runge-pole-criterion",
  "az1:def:runge-pair",
  "az1:lem:runge-relative-fill",
  "az1:thm:runge-pair-sufficient",
  "az1:lem:runge-component-separation",
  "az1:thm:runge-pair-criterion",
  "az1:thm:runge-exhaustion",
  "az1:lem:mergelyan-smoothing",
  "az1:lem:mergelyan-square-decomposition",
  "az1:lem:mergelyan-replacement-kernel",
  "az1:lem:mergelyan-local-replacement",
  "az1:lem:mergelyan-grid-sum",
  "az1:thm:mergelyan",
  "az1:cor:mergelyan-algebra-criterion",
  "az1:def:jordan-arc",
  "az1:lem:jordan-arc-complement",
  "az1:thm:walsh-classical",
  "az1:lem:walsh-interpolation",
  "az1:thm:walsh-polynomial-interpolation",
  "az1:thm:walsh-rational-jordan"
]
QUALIFIED = [
  "AM2-12::ma2:ch:approximation",
  "AZ1-11::az1:thm:weierstrass-holomorphic-limit",
  "AZ1-07::az1:lem:separating-cycle",
  "AZ1-07::az1:thm:global-cauchy",
  "AZ1-10::az1:cor:maximum-modulus-boundary",
  "DT-07::def:mollifier21",
  "GT-05::thm:topog-tietze",
  "AZ1-06::az1:thm:cauchy-goursat-triangle",
  "AZ1-08::az1:thm:morera",
  "AZ1-12::az1:prop:cauchy-transform-bounded",
  "AZ1-12::az1:prop:cauchy-transform-exterior",
  "AZ1-07::az1:thm:cauchy-pompeiu",
  "AZ1-07::az1:thm:winding-local-constancy",
  "AZ1-07::az1:thm:winding-integer",
  "AZ1-07::az1:thm:holomorphic-root-criterion",
  "AZ1-01::az1:lem:polygonal-domain",
  "GT-08::rem:topog-spojnosc-luk",
  "TOP-11::thm:alexander-v4",
  "AZ1-29::az1:lem:jordan-closed-disk-model",
  "AZ1-08::az1:thm:cauchy-estimates",
  "AZ1-28::az1:thm:riemann-mapping",
  "AZ1-29::az1:thm:caratheodory-jordan",
  "AM2-12::ma2:thm:approx-stone-complex"
]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class HolomorphicApproximationAcceptance(unittest.TestCase):
    def test_book_order_and_identity(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        book = next(b for b in books if b["id"] == "complex_analysis_i")
        self.assertEqual(book["chapters"][:35], PRIOR + [CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source)
        self.assertEqual(inputs, book["chapters"])
        self.assertEqual(inputs.count(CHAPTER), 1)
        self.assertEqual(parse(CHAPTER).id, "AZ1-35")
        self.assertFalse((ROOT / "drafts/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex").exists())

    def test_manifest(self):
        manifest = json.loads((ROOT / "catalog/complex_analysis_i_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([x["path"] for x in manifest["chapters"]][:35], PRIOR + [CHAPTER])
        entry = manifest["chapters"][34]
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
        self.assertEqual(len(qualified), 27)
        self.assertEqual({ref.target for ref in qualified}, set(QUALIFIED))
        self.assertEqual(len(local), 32)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, "AZ1-35")
        for d in docs[1:]:
            self.assertFalse(set(LABELS) & {label.name for label in d.labels}, d.id)

if __name__ == "__main__":
    unittest.main()
