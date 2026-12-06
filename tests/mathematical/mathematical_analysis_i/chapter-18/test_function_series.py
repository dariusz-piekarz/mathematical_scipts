"""Regression coverage for the scalar functional-series chapter."""
from fractions import Fraction as F
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[4]
BOOK = "mathematical_analysis_i"
NEW = "chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex"
ELEMENTARY = "chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex"


class FunctionalSeriesTest(unittest.TestCase):
    def test_book_order_and_labels(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        book = next(b for b in catalog["books"] if b["id"] == BOOK and b["language"] == "pl")
        self.assertEqual(book["chapters"][17:19], [NEW, ELEMENTARY])
        self.assertEqual(len(book["chapters"]), len(set(book["chapters"])))
        tex = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/mathematical_analysis_i/[^}]+)\}", tex), book["chapters"])
        owners = {}
        for path in book["chapters"]:
            for label in re.findall(r"\\label\{([^}]+)\}", (ROOT / path).read_text(encoding="utf-8")):
                self.assertNotIn(label, owners)
                owners[label] = path
        for label in ("ma1:thm:uniform-cauchy", "ma1:thm:weierstrass-test",
                      "ma1:thm:cauchy-hadamard", "ma1:cor:power-ratio",
                      "ma1:cor:continuous-function-series", "ma1:thm:power-abel-boundary"):
            self.assertEqual(owners[label], NEW)
        source = (ROOT / ELEMENTARY).read_text(encoding="utf-8")
        for label in ("ma1:thm:weierstrass-test", "ma1:thm:cauchy-hadamard",
                      "ma1:cor:power-ratio", "ma1:cor:continuous-function-series"):
            self.assertIn(r"\ref{" + label + "}", source)

    def test_qualified_aliases(self):
        data = json.loads((ROOT / "application/config/ALIASY_PO_SCALENIACH.json").read_text(encoding="utf-8"))
        aliases = {(x["old_document"], x["old_label"]): (x["target_document"], x["target_label"])
                   for x in data["qualified_label_aliases"]}
        mapping = json.loads((ROOT / "catalog/am1_function_series_insertion.json").read_text(encoding="utf-8"))
        extension = json.loads((ROOT / "catalog/am1_series_calculus_approximation_integration.json").read_text(encoding="utf-8"))
        introduced = extension["introduced_labels"]
        moved = extension["relocated_labels"]
        for row in moved:
            for previous in (row["old_document"], row["historical_document"]):
                self.assertEqual(aliases[(previous, row["label"])], (row["target_document"], row["label"]))
        for row in mapping["renames"]:
            source = (ROOT / row["to"]).read_text(encoding="utf-8")
            for label in re.findall(r"\\label\{([^}]+)\}", source):
                if label in introduced.get(row["new_document"], []):
                    continue
                if any(m["label"] == label and m["target_document"] == row["new_document"] for m in moved):
                    continue
                self.assertEqual(aliases[(row["old_document"], label)], (row["new_document"], label))

    def test_new_post_renumbering_labels_have_no_fabricated_alias(self):
        extension = json.loads((ROOT / "catalog/am1_series_calculus_approximation_integration.json").read_text(encoding="utf-8"))
        data = json.loads((ROOT / "application/config/ALIASY_PO_SCALENIACH.json").read_text(encoding="utf-8"))
        aliases = {(x["old_document"], x["old_label"]) for x in data["qualified_label_aliases"]}
        mapping = json.loads((ROOT / "catalog/am1_function_series_insertion.json").read_text(encoding="utf-8"))
        for row in mapping["renames"]:
            for label in extension["introduced_labels"].get(row["new_document"], []):
                with self.subTest(document=row["new_document"], label=label):
                    source = (ROOT / row["to"]).read_text(encoding="utf-8")
                    self.assertIn(r"\label{" + label + "}", source)
                    self.assertNotIn((row["old_document"], label), aliases)

    def test_telescoping_and_geometric_tail(self):
        for n in range(1, 13):
            for j in range(9):
                x = F(j, 8)
                self.assertEqual(sum((1-x)*x**k for k in range(n)), 1-x**n)
                self.assertLessEqual(x/(1+n*x), F(1,n))
                r = F(3,4)
                y = r*x
                self.assertLessEqual(abs(1/(1-y)-sum(y**k for k in range(n+1))),
                                     r**(n+1)/(1-r))

    def test_dirichlet_tail_and_summation_by_parts(self):
        for p in range(1, 10):
            for q in range(p, 14):
                for x in (F(0), F(1,2), F(3), F(20)):
                    self.assertLessEqual(abs(sum(F((-1)**(n-1),1)/(n+x) for n in range(p,q+1))), 2/(p+x))
                a = lambda n: F(n % 3 - 1)
                b = lambda n: F(1,n+1)
                A = lambda k: sum(a(n) for n in range(p,k+1))
                self.assertEqual(sum(a(n)*b(n) for n in range(p,q+1)),
                                 A(q)*b(q)+sum(A(n)*(b(n)-b(n+1)) for n in range(p,q)))


if __name__ == "__main__":
    unittest.main()
