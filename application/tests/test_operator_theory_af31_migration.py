"""AF31 migration preflight; distinguish shared raw labels from qualified ownership."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def labels(path):
    return re.findall(r"\\label\s*\{([^{}]+)\}", read(path))


class AF31MigrationPreflight(unittest.TestCase):
    def test_inventory_and_consumers(self):
        manifest = json.loads(read("catalog/operator_theory_af31_preflight.json"))
        aliases = manifest["qualified_label_aliases"]
        old = [a["old_label"] for a in aliases]
        self.assertEqual(len(old), 19)
        self.assertEqual(len(set(old)), len(old))
        self.assertCountEqual(old, labels(manifest["source_path"]))
        for alias in aliases:
            self.assertIn(alias["target_label"],
                          labels(manifest["target_paths"][alias["target_document"]]))
        registered = {p for b in json.loads(read("catalog/books.json"))["books"]
                      for p in b["chapters"]}
        self.assertIn(manifest["source_path"], registered)
        self.assertLessEqual(set(manifest["target_paths"].values()), registered)
        shared = set(manifest["shared_raw_labels"])
        self.assertEqual(shared, set(old) & set(labels(manifest["target_paths"]["AM2-07"])))
        refs = re.compile(r"\\(?:ref|eqref|pageref|autoref|cref|Cref|hyperref)\s*[\{\[]([^{}\[\]]+)[\}\]]")
        for path in sorted(registered - {manifest["source_path"]}):
            for number, line in enumerate(read(path).splitlines(), 1):
                raw = set(refs.findall(line)) & set(old)
                if raw or "FA-31" in line or "AF-31" in line:
                    kind = "shared" if raw and raw <= shared else "direct"
                    print(f"AF31 consumer [{kind}] {path}:{number}: {line.strip()}")


if __name__ == "__main__":
    unittest.main()
