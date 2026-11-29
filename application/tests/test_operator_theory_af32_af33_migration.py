"""Migration preflight: verify complete source label maps and inventory consumers."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")

def labels(source):
    return re.findall(r"\\label\s*\{([^{}]+)\}", source)

class AF32AF33MigrationPreflight(unittest.TestCase):
    def test_inventory(self):
        manifest = json.loads(read("catalog/operator_theory_af32_af33_preflight.json"))
        registered = {p for b in json.loads(read("catalog/books.json"))["books"]
                      for p in b["chapters"]}
        refs = re.compile(r"\\(?:ref|eqref|pageref|autoref|cref|Cref|hyperref)\s*[\{\[]([^{}\[\]]+)[\}\]]")
        for migration in manifest["migrations"]:
            with self.subTest(source=migration["source_document"]):
                source = migration["source_path"]
                aliases = migration["qualified_label_aliases"]
                old = [a["old_label"] for a in aliases]
                self.assertEqual(len(old), len(set(old)))
                self.assertCountEqual(old, labels(read(source)))
                self.assertIn(source, registered)
                self.assertLessEqual(set(migration["target_paths"].values()), registered)
                for alias in aliases:
                    target = migration["target_paths"][alias["target_document"]]
                    self.assertIn(alias["target_label"], labels(read(target)))
                doc = migration["source_document"]
                # Diagnostic phase: consumers are listed, not yet forbidden.
                # Before deactivation, tighten this to a zero-consumer assertion.
                for path in sorted(registered - {source}):
                    for line_no, line in enumerate(read(path).splitlines(), 1):
                        raw = set(refs.findall(line)) & set(old)
                        if raw or doc in line or doc.replace("FA-", "AF-") in line:
                            print(f"{doc} consumer {path}:{line_no}: {line.strip()}")

if __name__ == "__main__":
    unittest.main()
