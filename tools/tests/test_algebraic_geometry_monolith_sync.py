"""Global integration checks for algebraic geometry TeX sources."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# The legacy monolith belongs to volume I only; use the explicit book catalog.
import json
BOOKS = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
VOL_I = next(b for b in BOOKS if b["id"] == "algebraic_geometry")
VOL_II = next(b for b in BOOKS if b["id"] == "algebraic_geometry_volume_ii")
VOL_III = next(b for b in BOOKS if b["id"] == "algebraic_geometry_volume_iii")
CHAPTERS = [ROOT / p for p in VOL_I["chapters"]]
MONOLITH = ROOT / "sources/pl/geometria_algebraiczna(1).tex"
SHARED = [
    ROOT / "shared/pl/rozdmuchanie_punktu_normalna.tex",
    ROOT / "shared/pl/slabe_twierdzenie_lefschetza.tex",
    ROOT / "shared/pl/rozdmuchanie_punktu_kohomologia.tex",
]


class ALGGlobalIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chapters = [p.read_text(encoding="utf-8") for p in CHAPTERS]
        cls.monolith = MONOLITH.read_text(encoding="utf-8")

    def test_monolith_matches_all_canonical_chapters(self):
        self.assertEqual([int(p.name[:2]) for p in CHAPTERS], list(range(11)))
        self.assertEqual(self.monolith.count(r"\chapter{"), 11)
        starts = []
        for i, source in enumerate(self.chapters):
            section = source.rstrip()
            title = section.splitlines()[0]
            with self.subTest(chapter=i):
                self.assertEqual(self.monolith.count(title), 1)
                start = self.monolith.index(title)
                starts.append(start)
                self.assertEqual(self.monolith[start:start + len(section)], section)
        self.assertEqual(starts, sorted(starts))
        self.assertTrue(self.monolith.rstrip().endswith(r"\end{document}"))

    def test_labels_and_references_in_all_chapters_and_shared_modules(self):
        all_text = "\n".join(self.chapters + [
            p.read_text(encoding="utf-8") for p in SHARED
        ])
        labels = re.findall(r"\\label\{([^}]+)\}", all_text)
        references = re.findall(
            r"\\(?:eqref|ref|autoref|pageref|cref|Cref)\{([^}]+)\}",
            all_text,
        )
        self.assertEqual(len(labels), len(set(labels)))
        # Eight AP-07 labels and one AP-06 label were moved out of ALG I.
        # Keep the historical count reconciliation and require every target.
        self.assertEqual(len(labels), 397 - 8 - 1 - 9 - 2 - 1 - 3 + 4)
        # Three former ALG-04 results moved to AP-15/AP-22; four new figure/example anchors.
        self.assertTrue({"pr:ag3-tangent-cones", "prz:ga4-whitney-normalizacja", "rem:ag-flat-xy-degeneration", "prz:ga6-cayley-wezly"} <= set(labels))
        ap_dir = ROOT / "chapters/pl/commutative_algebra"
        for owner, label in ((15, "lem:param-local"), (15, "tw:dvr"), (22, "st:kahler")):
            with self.subTest(migrated_to_AP=label):
                target = next(ap_dir.glob(f"{owner:02}-*.tex")).read_text(encoding="utf-8")
                self.assertNotIn(label, labels)
                self.assertEqual(target.count(r"\label{" + label + "}"), 1)
                self.assertIn(r"\atlasref{AP-" + f"{owner:02}" + "::" + label + "}", all_text)
        ap06 = next(ap_dir.glob("06-*.tex")).read_text(encoding="utf-8")
        ap07 = next(ap_dir.glob("07-*.tex")).read_text(encoding="utf-8")
        moved = {
            "lem:integral-finite": "aa:tw:integral-finite-type-finite-module",
            "lem:determinant-integral": "aa:tw:integral-finite-type-finite-module",
            "lem:field-integral": "lem:field-integral",
            "tw:integrality-module": "aa:lem:integrality-determinant",
            "lem:integral-field": "lem:field-integral",
            "tw:lying-over": "aa:tw:integral-lying-over",
            "tw:incomparability": "aa:tw:integral-incomparability",
            "tw:going-up": "aa:tw:integral-going-up",
        }
        for previous, target in moved.items():
            with self.subTest(migrated=previous):
                self.assertNotIn(previous, labels)
                self.assertEqual(ap07.count(r"\label{" + target + "}"), 1)
        ap08 = next(ap_dir.glob("08-*.tex")).read_text(encoding="utf-8")
        for label in ("tw:weak-NS", "tw:strong-NS", "lem:independence-algebraic",
                      "lem:localization-not-field", "tw:zariski-lemma",
                      "lem:extension-trivial", "wn:maximal-point", "lem:rabinowitsch",
                      "tw:noether-norm"):
            with self.subTest(migrated_to_AP08=label):
                self.assertNotIn(label, labels)
                self.assertEqual(ap08.count(r"\label{" + label + "}"), 1)
        ap09 = next(ap_dir.glob("09-*.tex")).read_text(encoding="utf-8")
        for previous, target in (("wn:dim-integral", "aa:cor:integral-dimension"),
                                 ("tw:dim-trdeg", "tw:dim-trdeg")):
            with self.subTest(migrated_to_AP09=previous):
                self.assertNotIn(previous, labels)
                self.assertEqual(ap09.count(r"\label{" + target + "}"), 1)
        ap10 = next(ap_dir.glob("10-*.tex")).read_text(encoding="utf-8")
        self.assertNotIn("tw:primary-kx", labels)
        self.assertEqual(ap10.count(r"\label{tw:primary-kx}"), 1)
        self.assertNotIn("tw:lokalizacja-plaska", labels)
        self.assertEqual(ap06.count(r"\label{tw:lokalizacja-plaska}"), 1)
        # Spectrum is now owned by AP-01; its former ALG definition must
        # not reappear in the monolith or the active ALG chapters.
        self.assertNotIn("ga:def:prime-spectrum", labels)
        ap01 = ROOT / "chapters/pl/commutative_algebra/01-idealy-pierwiastniki-i-spektrum.tex"
        self.assertEqual(ap01.read_text(encoding="utf-8").count(r"\label{ga:def:prime-spectrum}"), 1)
        self.assertIn(r"\atlasref{AP-01::ga:def:prime-spectrum}", all_text)
        self.assertFalse(set(references) - set(labels))

    def test_volume_ii_has_separate_entrypoint_and_stable_labels(self):
        paths = [ROOT / p for p in VOL_II["chapters"]]
        self.assertTrue(paths)
        self.assertEqual([int(p.name[:2]) for p in paths],
                         list(range(11, 11 + len(paths))))
        self.assertFalse(set(paths) & set(CHAPTERS))
        driver = (ROOT / VOL_II["entrypoint"]).read_text(encoding="utf-8")
        self.assertIn(r"\setcounter{chapter}{10}", driver)
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/algebraic_geometry/[^}]+)\}", driver)
        self.assertEqual(inputs, VOL_II["chapters"])
        source = "\n".join(p.read_text(encoding="utf-8") for p in paths)
        labels = re.findall(r"\\label\{([^}]+)\}", source)
        prior = set(re.findall(r"\\label\{([^}]+)\}", "\n".join(self.chapters + [
            p.read_text(encoding="utf-8") for p in SHARED])))
        self.assertEqual(len(labels), len(set(labels)))
        self.assertFalse(set(labels) & prior)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref|pageref)\{([^}]+)\}", source)) - set(labels))
        ap10 = next((ROOT / "chapters/pl/commutative_algebra").glob("10-*.tex")).read_text(encoding="utf-8")
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-10-alias-and-source-proposal-07.json").read_text(encoding="utf-8"))
        for row in proposal["add"]:
            if row["old_document"] == "ALG-17":
                self.assertNotIn(row["old_label"], labels)
                self.assertEqual(ap10.count(r"\label{" + row["target_label"] + "}"), 1)
        self.assertIn("ga:sec:local-associated-primes", labels)
        self.assertIn("ga:ch:schemes", labels)
        for label in ("ringed-space", "locally-ringed-space", "locally-ringed-space-morphism"):
            self.assertIn("ga:def:" + label, prior)
            self.assertIn(r"\atlasref{ALG-04::ga:def:" + label + "}", source)

    def test_volume_iii_has_separate_entrypoint_and_stable_labels(self):
        earlier = CHAPTERS + [ROOT / p for p in VOL_II["chapters"]]
        paths = [ROOT / p for p in VOL_III["chapters"]]
        self.assertTrue(paths)
        self.assertEqual([int(p.name[:2]) for p in paths],
                         list(range(len(earlier), len(earlier) + len(paths))))
        self.assertEqual(len(set(earlier + paths)), len(earlier + paths))
        actual = set((ROOT / "chapters/pl/algebraic_geometry").glob("*.tex"))
        self.assertEqual(actual, set(earlier + paths))
        self.assertNotIn(VOL_III["entrypoint"], (VOL_I["entrypoint"], VOL_II["entrypoint"]))
        driver = (ROOT / VOL_III["entrypoint"]).read_text(encoding="utf-8")
        self.assertIn(r"\setcounter{chapter}{" + str(len(earlier) - 1) + "}", driver)
        inputs = re.findall(r"\\input\{\.\./\.\./(chapters/pl/algebraic_geometry/[^}]+)\}", driver)
        self.assertEqual(inputs, VOL_III["chapters"])
        source = "\n".join(p.read_text(encoding="utf-8") for p in paths)
        labels = re.findall(r"\\label\{([^}]+)\}", source)
        prior = set(re.findall(r"\\label\{([^}]+)\}", "\n".join(
            p.read_text(encoding="utf-8") for p in earlier + SHARED)))
        self.assertEqual(len(labels), len(set(labels)))
        self.assertFalse(set(labels) & prior)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref|pageref)\{([^}]+)\}", source)) - set(labels))

    def test_shared_dependencies_and_labels_in_monolith(self):
        active = "\n".join(self.chapters)
        for p in SHARED:
            self.assertIn(r"\input{../../shared/pl/" + p.name + "}", active)
        labels = lambda text: set(re.findall(r"\\label\{([^}]+)\}", text))
        self.assertEqual(labels(active), labels(self.monolith))


if __name__ == "__main__":
    unittest.main()
