"""AF30 migration preflight: verify exact targets and enumerate consumers."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def labels(path):
    return re.findall(r"\\label\s*\{([^{}]+)\}", read(path))


class AF30MigrationPreflight(unittest.TestCase):
    def test_inventory_and_consumers(self):
        manifest = json.loads(read("catalog/operator_theory_af30_preflight.json"))
        aliases = manifest["qualified_label_aliases"]
        old = [a["old_label"] for a in aliases]
        self.assertEqual(len(old), 16)
        self.assertEqual(len(set(old)), len(old))
        active = manifest["status"] in {"active_pending_validation", "active"}
        source = manifest["archive_path"] if active else manifest["source_path"]
        self.assertCountEqual(old, labels(source))
        if not active and manifest.get("archive_path"):
            self.assertEqual(read(manifest["source_path"]), read(manifest["archive_path"]))
        for alias in aliases:
            path = manifest["target_paths"][alias["target_document"]]
            self.assertIn(alias["target_label"], labels(path))
        registered = {p for b in json.loads(read("catalog/books.json"))["books"]
                      for p in b["chapters"]}
        if active:
            self.assertNotIn(manifest["source_path"], registered)
            self.assertFalse((ROOT / manifest["source_path"]).exists())
            self.assertNotIn(manifest["archive_path"], registered)
            config = json.loads(read("application/config/ALIASY_PO_SCALENIACH.json"))
            for alias in aliases:
                self.assertIn(alias, config["qualified_label_aliases"])
        else:
            self.assertIn(manifest["source_path"], registered)
        self.assertLessEqual(set(manifest["target_paths"].values()), registered)
        refs = re.compile(r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\s*\{([^{}]+)\}")
        consumers = []
        for path in sorted(registered - {manifest["source_path"]}):
            for number, line in enumerate(read(path).splitlines(), 1):
                if set(refs.findall(line)).intersection(old) or "FA-30" in line or "AF-30" in line:
                    consumers.append(f"{path}:{number}: {line.strip()}")
        self.assertEqual(consumers, [], "Remaining AF30 references:\n" + "\n".join(consumers))


if __name__ == "__main__":
    unittest.main()
