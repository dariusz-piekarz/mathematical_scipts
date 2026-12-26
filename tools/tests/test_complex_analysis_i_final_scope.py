"""AZ I final scope: stable IDs, catalog/manifest, and exact reference owners."""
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

NEW = [
  [
    "chapters/pl/complex_analysis_i/39-rozklad-wartosci.tex",
    "AZ1-39",
    "az1:ch:value-distribution"
  ],
  [
    "chapters/pl/complex_analysis_i/40-teoria-nevanlinny.tex",
    "AZ1-40",
    "az1:ch:nevanlinna-theory"
  ],
  [
    "chapters/pl/complex_analysis_i/41-przestrzen-funkcji-holomorficznych.tex",
    "AZ1-41",
    "az1:ch:holomorphic-function-space"
  ],
  [
    "chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex",
    "AZ1-42",
    "az1:ch:hardy-spaces"
  ],
  [
    "chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex",
    "AZ1-43",
    "az1:ch:hardy-factorization"
  ],
  [
    "chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex",
    "AZ1-44",
    "az1:ch:bergman-spaces"
  ],
  [
    "chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex",
    "AZ1-45",
    "az1:ch:holomorphic-interpolation"
  ],
  [
    "chapters/pl/complex_analysis_i/46-zaawansowana-teoria-h-infinity.tex",
    "AZ1-46",
    "az1:ch:advanced-h-infinity"
  ],
  [
    "chapters/pl/complex_analysis_i/47-funkcje-gamma-i-beta.tex",
    "AZ1-47",
    "az1:ch:complex-gamma-beta"
  ],
  [
    "chapters/pl/complex_analysis_i/48-funkcja-dzeta-riemanna.tex",
    "AZ1-48",
    "az1:ch:riemann-zeta"
  ],
  [
    "chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex",
    "AZ1-49",
    "az1:ch:elliptic-functions"
  ],
  [
    "chapters/pl/complex_analysis_i/50-funkcje-specjalne-i-przedluzenia.tex",
    "AZ1-50",
    "az1:ch:complex-special-functions"
  ]
]
EXTERNAL = [
  "chapters/pl/mathematical_analysis_i/35-funkcje-specjalne.tex",
  "chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex",
  "chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex",
  "chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex",
  "chapters/pl/mathematical_analysis_i/32-calki-niewlasciwe.tex",
  "chapters/pl/mathematical_analysis_ii/11-szeregi-potegowe.tex",
  "chapters/pl/general_topology/18-przestrzenie-odwzorowan-i-topologia-zwarto-otwarta.tex",
  "chapters/pl/functional_analysis/05-przestrzenie-lokalnie-wypukle-i-seminormy.tex",
  "chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex",
  "chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex",
  "chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex",
  "chapters/pl/harmonic_analysis/09-operator-maksymalny.tex",
  "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
  "chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex",
  "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
  "chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex",
  "chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex",
  "chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex",
  "chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex",
  "chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex",
  "chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex",
  "chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex",
  "chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex",
  "chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex",
  "chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex",
  "chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex",
  "chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex",
  "chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex"
]
COUNTS = [[13,15,12],[19,17,20],[14,27,5],[16,45,13],[20,51,8],[17,37,12],[28,36,36],[22,32,20],[12,17,4],[16,26,20],[14,17,11],[15,25,3]]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class FinalScopeAcceptance(unittest.TestCase):
    def setUp(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        self.book = next(b for b in books if b["id"] == "complex_analysis_i")
        self.paths = self.book["chapters"]

    def test_scope_and_manifest(self):
        self.assertEqual(len(self.paths), 50)
        self.assertEqual(self.paths[38:], [p for p, _, _ in NEW])
        self.assertEqual({int(Path(p).name[:2]) for p in self.paths}, set(range(1, 51)))
        source = (ROOT / self.book["entrypoint"]).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/complex_analysis_i/[^}]+)\}", source), self.paths)
        manifest = json.loads((ROOT / "catalog/complex_analysis_i_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([x["path"] for x in manifest["chapters"]], self.paths)
        for entry in manifest["chapters"][38:]:
            data = (ROOT / entry["path"]).read_bytes()
            self.assertEqual(entry["size_bytes"], len(data))
            self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())
        for path, doc_id, _ in NEW:
            self.assertEqual(parse(path).id, doc_id)
            retained_draft = ROOT / path.replace("chapters/", "drafts/", 1)
            if doc_id in ("AZ1-40", "AZ1-41", "AZ1-42", "AZ1-43", "AZ1-44", "AZ1-45", "AZ1-46") and retained_draft.exists():
                self.assertEqual(retained_draft.read_bytes().split(b"\n", 1)[1],
                                 (ROOT / path).read_bytes().split(b"\n", 1)[1])
            else:
                self.assertFalse(retained_draft.exists())

    def test_register_alignment(self):
        for name in ("audit_registry", "global_detail_audit", "example_detail_audit",
                     "global_library_inventory"):
            with self.subTest(register=name):
                register = json.loads((ROOT / "catalog" / (name + ".json")).read_text(encoding="utf-8"))
                book = next(b for b in register["books"] if b["id"] == "complex_analysis_i")
                self.assertEqual([entry["path"] for entry in book["chapters"]], self.paths)
                if name == "global_library_inventory":
                    self.assertEqual(book["chapter_count"], len(self.paths))
                    self.assertEqual([entry["display_order"] for entry in book["chapters"]], list(range(1, 51)))

    def test_exact_resolver(self):
        docs = [parse(p) for p in self.paths + EXTERNAL]
        owners = [Owner(d.id, label.name, label.entity_id) for d in docs for label in d.labels]
        for (path, doc_id, chapter_label), (labels, qualified, local) in zip(NEW, COUNTS):
            with self.subTest(doc=doc_id):
                doc = next(d for d in docs if d.id == doc_id)
                names = {label.name for label in doc.labels}
                self.assertIn(chapter_label, names)
                self.assertEqual(len(doc.labels), labels)
                self.assertEqual(len(names), labels)
                q = [r for r in doc.references if r.command == "atlasref"]
                l = [r for r in doc.references if r.command != "atlasref"]
                self.assertEqual(len(q), qualified)
                self.assertEqual(len(l), local)
                for ref in q:
                    result = resolve(doc.id, ref.target, owners)
                    self.assertEqual(result.status, "external_resolved", ref.target)
                    self.assertEqual(result.owner.occurrence_id, ref.target)
                for ref in l:
                    result = resolve(doc.id, ref.target, owners)
                    self.assertIsNotNone(result.owner, ref.target)
                    self.assertEqual(result.owner.document_id, doc.id)
                for other in docs:
                    if other.id.startswith("AZ1-") and other.id != doc.id:
                        self.assertFalse(names & {label.name for label in other.labels}, other.id)

if __name__ == "__main__":
    unittest.main()
