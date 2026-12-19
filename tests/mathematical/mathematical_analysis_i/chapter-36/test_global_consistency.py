"""AM1 global structural and migration regression.

Explicit labels and alias targets, not a proof of semantic acyclicity.
"""
import json
import re
import unittest
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[4]


class AM1Consistency(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8-sig"))["books"]
        cls.owners = {}
        cls.sources = {}
        for prefix, book_id in (("AM1", "mathematical_analysis_i"),
                                ("AM2", "mathematical_analysis_ii"),
                                ("RTPC", "extended_differentiation_integration")):
            book = next(b for b in books if b["id"] == book_id)
            for path in book["chapters"]:
                n = Path(path).name.split("-", 1)[0]
                doc = f"{prefix}-{n}"
                source = (ROOT / path).read_text(encoding="utf-8-sig")
                source = re.sub(r"\\begin\s*\{(lstlisting|verbatim|Verbatim|minted)\}[\s\S]*?\\end\s*\{\1\}", "", source)
                source = re.sub(r"(?<!\\)%[^\n]*", "", source)
                cls.sources[doc] = source
                cls.owners[doc] = Counter(re.findall(r"\\label\s*\{([^{}]+)\}", source))
        cls.config = json.loads((ROOT / "application/config/ALIASY_PO_SCALENIACH.json").read_text(encoding="utf-8-sig"))

    def test_am1_unique_labels_and_plain_references(self):
        sources = {d: s for d, s in self.sources.items() if d.startswith("AM1-")}
        labels = Counter()
        for d in sources:
            labels.update(self.owners[d])
        self.assertEqual(len(sources), 37)
        self.assertFalse([k for k, count in labels.items() if count != 1])
        book = (ROOT / "books/pl/mathematical_analysis_i.tex").read_text(encoding="utf-8-sig")
        imports = set(re.findall(r"\\amoneimportRTPC\{([^{}]+)\}", book))
        rtpc = Counter()
        for d, owned in self.owners.items():
            if d.startswith("RTPC-"):
                rtpc.update(owned)
        for label in imports:
            self.assertEqual(rtpc[label], 1, label)
        for doc, source in sources.items():
            for value in re.findall(r"\\(?:ref|eqref|autoref|pageref|nameref|cref|Cref)\*?\s*\{([^{}]+)\}", source):
                for label in value.split(","):
                    label = label.strip()
                    self.assertTrue(label in labels or label in imports, (doc, label))

    def test_am1_migration_targets(self):
        rows = self.config["qualified_label_aliases"]
        keys = Counter((r["old_document"], r["old_label"]) for r in rows)
        relevant = [r for r in rows if r["old_document"].startswith("AM1-")
                    or r["target_document"].startswith("AM1-")]
        self.assertTrue(relevant)
        for r in relevant:
            old = (r["old_document"], r["old_label"])
            new = (r["target_document"], r["target_label"])
            with self.subTest(old=old, new=new):
                self.assertEqual(keys[old], 1)
                self.assertEqual(self.owners.get(new[0], {}).get(new[1], 0), 1)
                self.assertFalse(self.owners.get(old[0], {}).get(old[1], 0))
                self.assertNotIn(new, keys)

    def test_legacy_jordan_and_nonborel_targets(self):
        aliases = {(r["old_document"], r["old_label"]):
                   (r["target_document"], r["target_label"])
                   for r in self.config["qualified_label_aliases"]}
        for label in ("it:thm:jordan-criterion", "it:ex:riemann-nonborel"):
            self.assertEqual(aliases[("AM1-29", label)], ("AM1-36", label))
            self.assertEqual(aliases[("AM1-35", label)], ("AM1-36", label))


if __name__ == "__main__":
    unittest.main()
