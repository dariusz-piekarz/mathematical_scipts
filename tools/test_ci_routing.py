"""Static routing contract for the ALG pilot, not a GitHub Actions emulator."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github/workflows"
NAMES = [
    f"algebraic-geometry-ch{i:02d}{'-draft' if 11 <= i <= 14 else ''}"
    for i in range(25)
] + ["algebraic-geometry-global-audit", "algebraic-geometry-final-acceptance"]


def paths_for(source):
    block = re.search(r"^  push:\n    branches:\n      - biblioteka-matematyczna-iteracja-6\n    paths:\n((?:      - '[^'\n]+'\n)+)", source, re.M)
    if not block:
        raise ValueError("Unexpected trigger structure; review contract")
    return re.findall(r"^      - '([^']+)'$", block[1], re.M)


def matches(pattern, path):
    # The pilot uses literal paths, * and ** only; fail on unsupported syntax.
    if any(c in pattern for c in "!?[]+{}\\"):
        raise ValueError(f"Unsupported pattern: {pattern}")
    regex = "".join(".*" if p == "**" else "[^/]*" if p == "*" else re.escape(p)
                    for p in re.split(r"(\*\*|\*)", pattern))
    return re.fullmatch(regex, path) is not None


class RoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {name: (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8") for name in NAMES}
        cls.paths = {name: paths_for(source) for name, source in cls.sources.items()}

    def routes(self, path):
        return {name for name, patterns in self.paths.items() if any(matches(p, path) for p in patterns)}

    def test_unique_marker(self):
        for name in NAMES:
            with self.subTest(name=name):
                self.assertEqual(self.routes(f".github/ci-requests/{name}.json"), {name})

    def test_no_routine_source_or_report_trigger(self):
        for path in ["chapters/pl/algebraic_geometry/24-example.tex",
                     "books/pl/algebraic_geometry_volume_iii.tex",
                     "catalog/global_detail_audit.json",
                     "audits/global/example.md"]:
            with self.subTest(path=path):
                self.assertEqual(self.routes(path), set())

    def test_shared_changes_still_trigger_global(self):
        final = "algebraic-geometry-final-acceptance"
        for path in ["latex/pl/example.tex", "shared/pl/example.tex",
                     "application/config/ALIASY_PO_SCALENIACH.json",
                     "application/backend/latex_parser.py",
                     "catalog/iteration_6_chapter_renames.json"]:
            with self.subTest(path=path):
                self.assertIn(final, self.routes(path))

    def test_gate_in_every_checkout(self):
        for name, source in self.sources.items():
            with self.subTest(name=name):
                self.assertIn("  workflow_dispatch:", source)
                checkouts = source.count("      - uses: actions/checkout@v4\n")
                self.assertGreater(checkouts, 0)
                self.assertEqual(source.count(f"run: python3 tools/validate_ci_request.py --workflow {name} "), checkouts)
                self.assertEqual(source.count("      - name: Validate explicit CI request and exact checkout\n"), checkouts)


if __name__ == "__main__":
    unittest.main()
