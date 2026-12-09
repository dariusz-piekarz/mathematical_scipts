"""Regression gates for AT/DG/AG dependency integrity.

Cross-book collisions are recorded for mathematical review, not renamed.
"""
from __future__ import annotations

import unittest
from pathlib import Path
import sys

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from audit_cross_volume_geometry_topology import audit, strip_tex_comments, read_sources, BOOKS


class CrossVolumeAuditTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_comments_exclude_phantom_labels_but_not_escaped_percent(self):
        src = (
            "a \\label{actual} % \\label{phantom}\n"
            "b \\% visible \\ref{actual} % \\ref{phantom}\n"
        )
        clean = strip_tex_comments(src)
        self.assertIn(r"\label{actual}", clean)
        self.assertIn(r"\ref{actual}", clean)
        self.assertNotIn(r"\label{phantom}", clean)
        self.assertNotIn(r"\ref{phantom}", clean)
        self.assertIn(r"\%", clean)

    def test_canonical_volumes_are_independent_and_complete_to_imported_scope(self):
        info = self.report["summary"]
        self.assertGreaterEqual(info["chapters"]["AT"], 30)
        self.assertGreaterEqual(info["chapters"]["DG"], 20)
        self.assertGreaterEqual(info["chapters"]["AG"], 11)
        self.assertEqual(set(self.report["volumes"]), {"AT", "DG", "AG"})

    def test_shared_math_sources_are_reused_by_path_not_copied(self):
        shared = self.report["shared_source_reuse"]
        self.assertEqual(set(shared), {
            "shared/pl/slabe_twierdzenie_lefschetza.tex",
            "shared/pl/rozdmuchanie_punktu_normalna.tex",
            "shared/pl/rozdmuchanie_punktu_kohomologia.tex",
        })
        # AT and AG source books have the same shared proofs and historic labels.
        for value in shared.values():
            self.assertEqual(value, ["AG", "AT"])
        conflicts = self.report["cross_volume_conflicts"]
        conflict_names = {item["label"] for item in conflicts}
        for protected in (
            "tw:ga10-weak", "thm:xvii-weak-lefschetz",
            "st:ga6-exceptional-normal", "lem:xvii-exceptional",
            "tw:ga10-blowup", "thm:xvii-blowup",
        ):
            self.assertNotIn(protected, conflict_names)

    def test_shared_proof_include_order_is_topologically_sound(self):
        for vol in ("AG", "AT"):
            names = [p["path"] for p in read_sources(BOOKS[vol])]
            normal = "shared/pl/rozdmuchanie_punktu_normalna.tex"
            cohom = "shared/pl/rozdmuchanie_punktu_kohomologia.tex"
            lefschetz = "shared/pl/slabe_twierdzenie_lefschetza.tex"
            self.assertIn(normal, names)
            self.assertIn(cohom, names)
            self.assertIn(lefschetz, names)
            self.assertLess(names.index(normal), names.index(cohom))

    def test_ambiguous_module_section_is_not_aliased_across_three_volumes(self):
        conflicts = {
            x["label"]: x for x in self.report["cross_volume_conflicts"]
        }
        triple = conflicts.get("sec:moduly")
        if triple is not None:
            self.assertEqual(set(triple["volume_owners"]), {"AT", "DG", "AG"})
            self.assertEqual(
                triple["status"], "requires_manual_mathematical_disambiguation"
            )
            self.assertEqual(len(triple["source_files"]), 3)

    def test_all_collisions_report_distinct_source_owners(self):
        for item in self.report["cross_volume_conflicts"]:
            self.assertGreater(len(set(item["source_files"])), 1)
            self.assertEqual(item["status"],
                             "requires_manual_mathematical_disambiguation")

    def test_review_pairs_cover_the_intersection_of_all_three_volumes(self):
        pairs = {(x["left"], x["right"]) for x in
                 self.report["overlap_candidates"]}
        for item in (
            ("AT-02", "DG-05"), ("AT-03", "DG-06"),
            ("AT-09", "DG-10"), ("AT-29", "AG-10"),
            ("AT-29", "AG-09"), ("AT-31", "DG-01"),
            ("AT-31", "DG-15"), ("AT-31", "DG-16"),
        ):
            self.assertIn(item, pairs)
        for item in self.report["overlap_candidates"]:
            self.assertEqual(item["decision"],
                             "review_and_preserve_union_of_unique_content")

    def test_baseline_missing_references_are_only_known_pending_DG_imports(self):
        for v in ("AT", "AG"):
            self.assertEqual(self.report["volumes"][v]["unresolved_references"], [])
            self.assertEqual(self.report["volumes"][v]["local_label_collisions"], [])
        known_pending = {
            "prz:thur-dop-nil-kontakt",
            "sec:rownanie-diraca",
            "subsec:dirac-koneksja",
            "sec:algebra-liego",
            "cor:bochner-vanishing",
            "cor:hodge-de-rham",
            "ch:chern-weil",
            "prop:euler-identification-26",
            "lem:angular-form-26",
            "thm:CGB-boundary-26",
            "ch:grafy-wezly-cztery",
            "prz:hodge-dwie-sfery-18",
        }
        actual = {
            item["label"] for item in
            self.report["volumes"]["DG"]["unresolved_references"]
        }
        self.assertLessEqual(actual, known_pending)
        for vol in ("AT", "DG", "AG"):
            self.assertFalse(
                self.report["volumes"][vol]["local_label_collisions"]
            )

    def test_overlap_metrics_track_unique_content_not_just_name_collisions(self):
        by_pair = {
            (x["left"], x["right"]): x
            for x in self.report["overlap_candidates"]
        }
        for item in by_pair.values():
            self.assertGreaterEqual(item["nontrivial_line_jaccard"], 0.0)
            self.assertLessEqual(item["nontrivial_line_jaccard"], 1.0)
            self.assertIn("shared_names", item["label_counts"])
            self.assertFalse(item["exact_source_match"])
        # The chapters develop independently; growth of unique material must
        # not fail a fixed Jaccard threshold. Check the actual metric and the
        # continued presence of both common and distinct material instead.
        root = Path(__file__).resolve().parents[2]
        for pair in (("AT-09", "DG-10"), ("AT-11", "DG-17")):
            with self.subTest(pair=pair):
                item = by_pair[pair]
                lines = []
                for source in item["sources"]:
                    text = strip_tex_comments(
                        (root / source).read_text(encoding="utf-8-sig"))
                    normalized = [" ".join(line.split()) for line in text.splitlines()]
                    lines.append({line for line in normalized if len(line) > 20})
                left, right = lines
                self.assertTrue(left & right)
                self.assertTrue(left - right)
                self.assertTrue(right - left)
                self.assertEqual(item["nontrivial_line_jaccard"],
                                 round(len(left & right) / len(left | right), 3))
                self.assertGreater(item["label_counts"]["shared_names"], 0)
                self.assertGreater(item["label_counts"]["left_only"], 0)
                self.assertGreater(item["label_counts"]["right_only"], 0)

    def test_no_external_unknown_label_is_claimed_resolved(self):
        for name, volume in self.report["volumes"].items():
            for item in volume["unresolved_references"]:
                self.assertEqual(item["external_candidates"], [])
                self.assertIn(item["status"],
                              ("not_in_imported_DG_scope",
                               "missing_in_three_imported_volumes"))
            for item in volume["unlinked_external_references"]:
                self.assertTrue(item["external_candidates"])
                self.assertIn(item["status"],
                              ("external_unique_unlinked",
                               "external_ambiguous_unlinked"))
        # This scope intentionally excludes 16 not-yet-imported DG chapters.
        self.assertEqual(self.report["policy"]["rename_labels"], False)
        self.assertFalse(self.report["policy"]
                         ["same_label_different_files_implies_same_theorem"])


if __name__ == "__main__":
    unittest.main()
