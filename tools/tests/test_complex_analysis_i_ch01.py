"""AZ1-01: scoped source, resolver and mathematical regression checks."""
from pathlib import Path
import itertools
import json
import math
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import parse_document, PREFIX_DOMAINS
from backend.label_registry import Owner, resolve
from backend.generator import PROJECT_TEMPLATE_KEYS

CHAPTER = "chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex"
DEPS = [
    "chapters/pl/mathematical_analysis_i/05-liczby-zespolone.tex",
    "chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex",
    "chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex",
    "chapters/pl/general_topology/08-spojnosc.tex",
    "chapters/pl/general_topology/17-uzwarcenia-aleksandrowa-i-cecha-stonea.tex",
    "chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex",
]


def chi(z, w):
    if z is None and w is None:
        return 0.0
    if z is None:
        return 1 / math.hypot(1, abs(w))
    if w is None:
        return 1 / math.hypot(1, abs(z))
    return abs(z-w) / (math.hypot(1, abs(z))*math.hypot(1, abs(w)))


def inv(z):
    if z is None:
        return 0j
    if z == 0:
        return None
    return 1/z


def sphere(z):
    if z is None:
        return (0., 0., 1.)
    a = abs(z)**2
    return (2*z.real/(1+a), 2*z.imag/(1+a), (a-1)/(1+a))


class GeometryTests(unittest.TestCase):
    def test_book_and_template(self):
        items = [b for b in json.loads((ROOT/"catalog/books.json").read_text(encoding="utf-8"))["books"]
                 if b["id"] == "complex_analysis_i"]
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["chapters"][0], CHAPTER)
        source = (ROOT/items[0]["entrypoint"]).read_text(encoding="utf-8")
        preamble = (ROOT/"application/config/preambles/AZ1.tex").read_text(encoding="utf-8")
        self.assertEqual(source.split(r"\begin{document}", 1)[0].strip(), preamble.strip())
        self.assertIn(r"\input{../../"+CHAPTER+"}", source)
        self.assertEqual(PROJECT_TEMPLATE_KEYS["AZ1"], "AZ1")
        self.assertEqual(PREFIX_DOMAINS["AZ1"], "analiza zespolona I")

    def test_real_parser_and_scoped_resolver(self):
        docs = [parse_document((ROOT/p).read_text(encoding="utf-8"), p) for p in [CHAPTER]+DEPS]
        doc = docs[0]
        self.assertEqual(doc.id, "AZ1-01")
        self.assertEqual(len(doc.labels), 13)
        self.assertEqual(len({l.name for l in doc.labels}), 13)
        owners = [Owner(d.id, l.name, l.entity_id) for d in docs for l in d.labels]
        qualified = [r for r in doc.references if r.command == "atlasref"]
        self.assertEqual(len(qualified), 9)
        for ref in qualified:
            with self.subTest(target=ref.target):
                result = resolve(doc.id, ref.target, owners)
                self.assertEqual(result.status, "external_resolved")
                self.assertEqual(result.owner.occurrence_id, ref.target)
        for ref in doc.references:
            if ref.command != "atlasref":
                result = resolve(doc.id, ref.target, owners)
                self.assertIsNotNone(result.owner, ref.target)
                self.assertEqual(result.owner.document_id, doc.id)

    def test_chordal_metric_and_inversion(self):
        points = [None, 0j, 1j, -1j, 1+0j, -1+0j, 2+3j, -4+5j]
        for z, w in itertools.product(points, repeat=2):
            d = chi(z, w)
            self.assertGreaterEqual(d, 0)
            self.assertLessEqual(d, 1+1e-14)
            self.assertAlmostEqual(d, chi(w, z), places=13)
            self.assertEqual(d == 0, z == w)
            self.assertAlmostEqual(d, chi(inv(z), inv(w)), places=13)
            self.assertAlmostEqual(d, math.dist(sphere(z), sphere(w))/2, places=13)
        for x,y,z in itertools.product(points, repeat=3):
            self.assertLessEqual(chi(x,z), chi(x,y)+chi(y,z)+1e-14)
        self.assertEqual(chi(0j,None), 1)

    def test_bounded_comparison(self):
        points = [0j, 1j, 2+1j, -2+2j]
        R = max(map(abs, points))
        for z,w in itertools.product(points, repeat=2):
            self.assertLessEqual(abs(z-w)/(1+R*R), chi(z,w)+1e-14)
            self.assertLessEqual(chi(z,w), abs(z-w)+1e-14)


if __name__ == "__main__":
    unittest.main()
