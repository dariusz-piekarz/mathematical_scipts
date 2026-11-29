"""Preflight for AF29 -> OP04/05/06: preserve all labels and locate consumers."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def labels(path):
    return re.findall(r"\\label\s*\{([^{}]+)\}", read(path))


class OperatorTheoryMigrationTest(unittest.TestCase):
    def test_af29_preflight(self):
        manifest = json.loads(read("catalog/operator_theory_migration.json"))
        aliases = manifest["qualified_label_aliases"]
        old = [a["old_label"] for a in aliases]
        self.assertEqual(len(old), 23)
        self.assertEqual(len(set(old)), len(old))
        active = manifest["status"] in {"active_pending_validation", "active"}
        source = manifest["archive_path"] if active else manifest["source_path"]
        self.assertCountEqual(old, labels(source))
        for alias in aliases:
            target = manifest["target_paths"][alias["target_document"]]
            self.assertIn(alias["target_label"], labels(target))
        books = json.loads(read("catalog/books.json"))["books"]
        registered = {p for b in books for p in b["chapters"]}
        if active:
            self.assertNotIn(manifest["source_path"], registered)
            self.assertFalse((ROOT / manifest["source_path"]).exists())
            self.assertNotIn(manifest["archive_path"], registered)
            config = json.loads(read("application/config/ALIASY_PO_SCALENIACH.json"))
            keys = {(a["old_document"], a["old_label"], a["target_document"], a["target_label"])
                    for a in config["qualified_label_aliases"]}
            for a in aliases:
                self.assertIn((a["old_document"], a["old_label"], a["target_document"], a["target_label"]), keys)
        else:
            self.assertIn(manifest["source_path"], registered)
        self.assertTrue(set(manifest["target_paths"].values()) <= registered)

        # Report actual consumers in the checked-out revision, not search-index
        # results from another branch. No source is modified at preflight.
        consumers = []
        legacy = set(old)
        refs = re.compile(r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\s*\{([^{}]+)\}")
        for path in sorted(registered):
            if path == manifest["source_path"]:
                continue
            for number, line in enumerate(read(path).splitlines(), 1):
                matches = set(refs.findall(line)) & legacy
                qualified = "FA-29" in line or "AF-29" in line
                if matches or qualified:
                    consumers.append(f"{path}:{number}: {line.strip()}")
        self.assertEqual(consumers, [], "Remaining AF29 references:\n" + "\n".join(consumers))


if __name__ == "__main__":
    unittest.main()
