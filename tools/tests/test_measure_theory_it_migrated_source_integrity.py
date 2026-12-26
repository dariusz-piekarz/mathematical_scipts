"""Retain IT-11 source regression against canonical measure theory chapters."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class MigratedLebesgueSourceIntegrity(unittest.TestCase):
    def setUp(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        prefixes = {"measure_theory": "ME", "geometric_measure_theory": "GMT"}
        self.sources = {
            prefixes[book["id"]] + "-" + Path(p).name[:2]: (ROOT / p).read_text(encoding="utf-8")
            for book in catalog["books"] if book["id"] in prefixes and book["language"] == "pl"
            for p in book["chapters"] if re.match(r"\d{2}-", Path(p).name)
        }
        # Haar measure is now owned by GRTOP-07, not the ME/GMT books.
        expected = {f"ME-{i:02}" for i in range(1, 23)} | {f"GMT-{i:02}" for i in range(1, 11)}
        self.assertEqual(set(self.sources), expected)
        grtop = next(b for b in catalog["books"] if b["id"] == "topological_groups" and b["language"] == "pl")
        self.assertIn("chapters/pl/topological_groups/07-miara-haara-na-grupach-lokalnie-zwartych.tex", grtop["chapters"])

    def test_fallback_precedes_first_use(self):
        source = self.sources["ME-08"]
        fallback = r"\providecommand{\atlasref}[2]{#2}"
        self.assertIn(fallback, source)
        first = source.find(r"\atlasref{")
        if first >= 0:
            self.assertLess(source.index(fallback), first)

    def test_canonical_lebesgue_targets(self):
        expected = {
            "ME-07": ("ch:calkowanie-lebesgue",),
            "ME-08": ("thm:mct", "thm:mct-ae", "thm:fatou", "thm:dct",
                   "cor:dct-l1", "cor:bct", "thm:sum-nonnegative-integrals",
                   "thm:sum-absolutely-integrable"),
            "ME-11": ("ch:parametry-calki",),
            "ME-12": ("thm:fubini-12",),
            "ME-13": ("thm:change-variables-13",),
            "ME-14": ("thm:riesz-fischer-14",),
            "GMT-02": ("thm:lebesgue-diff-25",),
        }
        for chapter, labels in expected.items():
            for label in labels:
                with self.subTest(chapter=chapter, label=label):
                    token = r"\label{" + label + "}"
                    self.assertEqual(self.sources[chapter].count(token), 1)
                    self.assertFalse(any(token in s for ch, s in self.sources.items() if ch != chapter))


if __name__ == "__main__":
    unittest.main()
