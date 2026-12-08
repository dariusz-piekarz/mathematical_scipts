"""AZ1-03: candidate activation, scoped references and explicit migration contract."""
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document
from backend.label_registry import Owner, resolve

CHAPTER = "chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex"
FIRST = "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex"
PREVIOUS = "chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex"
DEPS = [
    FIRST,
    PREVIOUS,
    "chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex",
    "chapters/pl/mathematical_analysis_ii/11-szeregi-potegowe.tex",
    "chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex",
]
ARCHIVE = "docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne.tex"
EXPECTED = [
    "ma2:ch:complex-elementary",
    "ma2:thm:complex-exp",
    "ma2:def:complex-trig",
    "ma2:thm:complex-trig-identities",
    "ma2:thm:complex-trig-zeros",
    "ma2:def:log-branch",
    "ma2:thm:principal-log",
    "ma2:thm:log-derivative",
    "ma2:thm:log-branches",
    "ma2:cor:log-strip",
    "ma2:fig:log-strip",
    "ma2:def:complex-power",
    "ma2:thm:complex-power",
    "ma2:cor:power-values",
    "ma2:thm:no-global-root",
    "ma2:thm:complex-inverse-solutions",
    "ma2:thm:complex-inverse-ratios",
    "ma2:thm:local-inverse-branches",
    "ma2:thm:standard-inverse-branches",
    "ma2:fig:inverse-cuts",
    "ma2:thm:principal-arcosh"
]
NEW_LABELS = ["az1:cor:exp-geometry", "az1:cor:exp-ode", "az1:def:principal-argument",
              "az1:lem:dalembert", "az1:thm:fundamental-algebra"]

def parse(path):
    return parse_document((ROOT / path).read_text(encoding="utf-8"), path)

class ComplexElementaryAcceptance(unittest.TestCase):
    def test_book_order(self):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        matches = [book for book in books if book["id"] == "complex_analysis_i"]
        self.assertEqual(len(matches), 1)
        book = matches[0]
        self.assertEqual(book["chapters"][:3], [FIRST, PREVIOUS, CHAPTER])
        source = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        inputs = [r"\input{../../" + p + "}" for p in (FIRST, PREVIOUS, CHAPTER)]
        for item in inputs:
            self.assertEqual(source.count(item), 1)
        self.assertEqual(sorted(source.index(item) for item in inputs),
                         [source.index(item) for item in inputs])
        self.assertNotIn("drafts/pl/complex_analysis_i/03-", source)

    def test_scoped_parser_and_resolver(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-03")
        self.assertEqual(len(doc.labels), 26)
        self.assertEqual({label.name for label in doc.labels}, set(EXPECTED + NEW_LABELS))
        self.assertEqual({label.name for label in parse(ARCHIVE).labels}, set(EXPECTED))
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        qualified = [ref for ref in doc.references if ref.command == "atlasref"]
        local = [ref for ref in doc.references if ref.command != "atlasref"]
        self.assertEqual(len(qualified), 34)
        self.assertEqual(len({ref.target for ref in qualified}), 19)
        self.assertEqual(len(local), 23)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in local:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner)
                self.assertEqual(result.owner.document_id, doc.id)
        for d in docs[1:]:
            self.assertFalse(set(EXPECTED + NEW_LABELS) & {label.name for label in d.labels}, d.id)

    def test_candidate_alias_contract_not_production_configuration(self):
        docs = [parse(p) for p in [CHAPTER] + DEPS]
        owners = [Owner(d.id, label.name, label.entity_id)
                  for d in docs for label in d.labels]
        aliases = {("", "AM2-12::" + label): ("AZ1-03", label)
                   for label in EXPECTED}
        for label in EXPECTED:
            with self.subTest(label=label):
                old = "AM2-12::" + label
                self.assertEqual(resolve("AZ1-02", old, owners).status, "missing")
                result = resolve("AZ1-02", old, owners, aliases=aliases)
                self.assertEqual(result.status, "alias_resolved")
                self.assertEqual(result.owner.occurrence_id, "AZ1-03::" + label)
                self.assertEqual(resolve("AZ1-02", "AM2-37::" + label,
                                         owners, aliases=aliases).status, "missing")
        approximation = docs[-1]
        self.assertEqual(approximation.id, "AM2-12")
        label = approximation.labels[0].name
        self.assertEqual(resolve("AZ1-02", "AM2-12::" + label,
                                 owners, aliases=aliases).owner.document_id, "AM2-12")

if __name__ == "__main__":
    unittest.main()
