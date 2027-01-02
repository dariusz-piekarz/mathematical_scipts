"""Catalog-wide FA coverage: test the actual parser and exact label resolver."""
import json
from pathlib import Path
import unittest

from backend.label_registry import Owner, qualified_occurrence, resolve
from backend.latex_parser import module_id, parse_document

from distribution_graph_migration import active, restructured, structure_plan

ROOT = Path(__file__).resolve().parents[2]


class FunctionalReferenceCoverageTest(unittest.TestCase):
    def test_all_fa_chapters_have_resolvable_cross_volume_reading_links(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        paths = {}
        for book in catalog["books"]:
            for filename in book["chapters"]:
                mid = module_id(Path(filename))
                self.assertNotIn(mid, paths, f"duplicate catalog ID: {mid}")
                paths[mid] = filename

        parsed = {}

        def load(mid):
            if mid not in parsed:
                self.assertIn(mid, paths)
                filename = paths[mid]
                parsed[mid] = parse_document(
                    (ROOT / filename).read_text(encoding="utf-8-sig"), filename)
                self.assertEqual(parsed[mid].id, mid)
            return parsed[mid]

        fa_ids = {mid for mid in paths if mid.startswith("FA-")}
        groups = [{mid} for mid in sorted(fa_ids)]
        migration = json.loads((ROOT / "catalog/operator_theory_migration.json").read_text(encoding="utf-8"))
        migrated = migration["status"] in {"active_pending_validation", "active"}
        if migrated:
            self.assertNotIn("FA-29", fa_ids)
            successors = set(migration["target_paths"])
            self.assertLessEqual(successors, paths.keys())
            groups.append(successors)
        af30 = json.loads((ROOT / "catalog/operator_theory_af30_preflight.json").read_text(encoding="utf-8"))
        migrated30 = af30["status"] in {"active_pending_validation", "active"}
        if migrated30:
            self.assertNotIn("FA-30", fa_ids)
            successors = set(af30["target_paths"])
            self.assertLessEqual(successors, paths.keys())
            groups.append(successors)
        af31 = json.loads((ROOT / "catalog/operator_theory_af31_preflight.json").read_text(encoding="utf-8"))
        migrated31 = af31["status"] in {"active_pending_validation", "active"}
        if migrated31:
            self.assertNotIn("FA-31", fa_ids)
            successors = set(af31["target_paths"])
            self.assertLessEqual(successors, paths.keys())
            groups.append(successors)
        spectral = json.loads((ROOT / "catalog/operator_theory_af32_af33_preflight.json").read_text(encoding="utf-8"))
        migrated_spectral = 0
        for row in spectral["migrations"]:
            if row["status"] in {"active_pending_validation", "active"}:
                migrated_spectral += 1
                self.assertNotIn(row["source_document"], fa_ids)
                successors = set(row["target_paths"])
                self.assertLessEqual(successors, paths.keys())
                groups.append(successors)
        # Five retired FA modules have explicit active successors; preserve
        # their cross-volume reading coverage as separate groups.
        redistributed = {
            "FA-14": {"RTPC-17"},
            "FA-15": {"RTPC-18"},
            "FA-15A": {"RTPC-21"},
            "FA-15B": {f"RTPC-{n:02d}" for n in range(22, 30)},
            "FA-16": {"FSG-04"},
        }
        renumbering = json.loads((ROOT / "catalog/functional_analysis_renumbering_preflight.json").read_text(encoding="utf-8"))
        reused = set()
        if renumbering["stage"] == "cutover_accepted":
            reused = {row["new_document"] for row in renumbering["renames"]}
            reused.update(f"FA-{n:02d}" for n in renumbering["new_chapter_numbers"])
        alias_config = json.loads((ROOT / "application/config/ALIASY_PO_SCALENIACH.json").read_text(encoding="utf-8"))
        for old, successors in redistributed.items():
            if old in reused:
                self.assertIn(old, fa_ids)
                historical = [a for a in alias_config["qualified_label_aliases"] if a["old_document"] == old]
                self.assertTrue(historical, old)
                for alias in historical:
                    self.assertIn(alias["target_document"], successors)
                    self.assertNotIn(alias["old_label"], {x.name for x in load(old).labels},
                                     f"retired label shadows historical alias: {old}::{alias['old_label']}")
                    self.assertEqual(sum(x.name == alias["target_label"] for x in load(alias["target_document"]).labels), 1)
            else:
                self.assertNotIn(old, fa_ids)
            self.assertLessEqual(successors, paths.keys())
            groups.append(successors)
        if active(catalog):
            self.assertGreaterEqual(len(fa_ids) + len(redistributed), 26 - int(migrated) - int(migrated30) - int(migrated31) - migrated_spectral)
            inherited = {f"DT-{n:02d}" for n in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)}
            if restructured():
                plan = structure_plan()
                for old in sorted(inherited):
                    successors = {f"DT-{r['number']:02d}"
                                  for r in plan["chapters"]
                                  if old in r["source_modules"] and r.get("target_path")}
                    self.assertTrue(successors, old)
                    self.assertLessEqual(successors, paths.keys())
                    groups.append(successors)
            else:
                self.assertLessEqual(inherited, paths.keys())
                groups.extend({mid} for mid in sorted(inherited))
        else:
            self.assertGreaterEqual(len(fa_ids) + len(redistributed), 35 - int(migrated) - int(migrated30) - int(migrated31) - migrated_spectral)

        config = json.loads((ROOT / "application/config/ALIASY_PO_SCALENIACH.json")
                            .read_text(encoding="utf-8"))
        aliases = {(a["old_document"], a["old_label"]):
                   (a["target_document"], a["target_label"])
                   for a in config["qualified_label_aliases"]}

        count = 0
        for group in groups:
            cross_targets = set()
            for mid in sorted(group):
                doc = load(mid)
                refs = [r for r in doc.references if r.command == "atlasref"]
                for r in refs:
                    with self.subTest(source=mid, line=r.line, label=r.target):
                        qualified = qualified_occurrence(r.target)
                        self.assertIsNotNone(qualified, "FA links must have explicit chapter ownership")
                        target, label = qualified
                        # Direct ownership has priority; otherwise follow the
                        # exact historical pair, not a global label-name search.
                        direct = load(target) if target in paths else None
                        if direct is None or not any(x.name == label for x in direct.labels):
                            target, label = aliases.get((target, label), (target, label))
                        target_doc = load(target)
                        owners = [Owner(target_doc.id, item.name, item.entity_id)
                                  for item in target_doc.labels if item.name == label]
                        self.assertEqual(len(owners), 1, "missing or ambiguous target")
                        decision = resolve(mid, target + "::" + label, owners)
                        self.assertEqual(decision.status, "external_resolved")
                        self.assertEqual(decision.owner, owners[0])
                        self.assertIsNotNone(decision.owner.entity_id)
                        if target.split("-", 1)[0] != mid.split("-", 1)[0]:
                            cross_targets.add((target, label))
            self.assertTrue(cross_targets, f"{group}: no cross-volume reading link")
            count += len(cross_targets)
        # Coverage may grow; the audited baseline must not silently shrink.
        self.assertGreaterEqual(count, 77)
