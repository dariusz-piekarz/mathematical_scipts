"""Cross-file regression checks for the canonical Polish measure theory book.

This is a structural/source audit; successful tests do not certify the
mathematical proofs, rendering, or completion of GitHub Actions.
Run: python -m unittest tools.tests.test_measure_theory_book_integrity -v
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "books/pl/measure_theory.tex"
PREFIX = "../../chapters/pl/measure_theory/"


def without_comments(source):
    """Remove TeX comments while preserving escaped percentage signs."""
    lines = []
    for line in source.splitlines():
        for i, char in enumerate(line):
            if char != "%":
                continue
            slash_count = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                slash_count += 1
                j -= 1
            if slash_count % 2 == 0:
                line = line[:i]
                break
        lines.append(line)
    return "\n".join(lines)


def imported_sources(master_path=MASTER, prefix=PREFIX):
    master = without_comments(master_path.read_text(encoding="utf-8"))
    imported = re.findall(r"\\input\{([^{}]+)\}", master)
    paths = [master_path.parent / value for value in imported if value.startswith(prefix)]
    return [path.resolve() for path in paths]


def corpus():
    return {
        path: without_comments(path.read_text(encoding="utf-8"))
        for path in imported_sources() + imported_sources(ROOT / "books/pl/geometric_measure_theory.tex", "../../chapters/pl/geometric_measure_theory/")
    }


class TestMeasureTheoryBookIntegrity(unittest.TestCase):
    def test_book_imports_exactly_22_ordered_chapters_and_two_supplements(self):
        paths = imported_sources()
        self.assertEqual(len(paths), 24)
        chapters = [path for path in paths if re.match(r"\d{2}-", path.name)]
        self.assertEqual(len(chapters), 22)
        self.assertEqual([path.name[:2] for path in chapters], [f"{n:02}" for n in range(1, 23)])
        self.assertEqual(len(set(paths)), len(paths))
        for path in paths:
            self.assertTrue(path.is_file(), f"Missing imported TeX source: {path}")
        for path in chapters:
            text = without_comments(path.read_text(encoding="utf-8"))
            self.assertEqual(
                len(re.findall(r"\\chapter(?:\[[^\]]*\])?\{", text)), 1,
                f"Expected exactly one chapter declaration: {path.name}",
            )

    def test_gmt_imports_thirty_two_ordered_chapters_and_two_supplements(self):
        paths = imported_sources(ROOT / "books/pl/geometric_measure_theory.tex", "../../chapters/pl/geometric_measure_theory/")
        self.assertEqual(len(paths), 34)
        self.assertEqual({p.name for p in paths if not re.match(r"\d{2}-", p.name)}, {"spis_oznaczen.tex", "indeks_definicji_i_twierdzen.tex"})
        self.assertEqual([p.name[:2] for p in paths if re.match(r"\d{2}-", p.name)], [f"{n:02}" for n in range(1, 33)])
        for path in paths:
            self.assertTrue(path.is_file(), str(path))

    def test_me_does_not_depend_on_gmt_labels(self):
        sources = corpus()
        me_paths = set(imported_sources())
        gmt_labels = {label for path, body in sources.items() if path not in me_paths
                      for label in re.findall(r"\\label\{([^{}]+)\}", body)}
        for path in me_paths:
            body = sources[path]
            refs = set(re.findall(r"\\(?:ref|eqref|pageref|autoref|nameref)\*?\{([^{}]+)\}", body))
            refs.update(re.findall(r"\\hyperref\[([^\]]+)\]", body))
            self.assertFalse(refs & gmt_labels, f"ME depends on GMT: {path.name}: {refs & gmt_labels}")

    def test_all_labels_unique_and_all_direct_references_resolve(self):
        sources = corpus()
        labels = {}
        for path, body in sources.items():
            for m in re.finditer(r"\\label\{([^{}]+)\}", body):
                label = m.group(1)
                self.assertNotIn(
                    label, labels,
                    f"Duplicate label {label!r}: {labels.get(label)} and {path.name}",
                )
                labels[label] = path.name
        self.assertGreaterEqual(len(labels), 300)
        refs = []
        for path, body in sources.items():
            for m in re.finditer(r"\\(?:ref|eqref|pageref|autoref|nameref|cref|Cref)\*?\{([^{}]+)\}", body):
                refs.extend((path.name, name.strip()) for name in m.group(1).split(","))
            for m in re.finditer(r"\\hyperref\[([^\]]+)\]", body):
                refs.append((path.name, m.group(1)))
        self.assertGreaterEqual(len(refs), 300)
        missing = [(path, name) for path, name in refs if name not in labels]
        self.assertFalse(missing, f"Unresolved direct cross-references: {missing[:30]!r}")

    def test_latex_environments_and_characteristic_function_notation(self):
        for path, body in corpus().items():
            stack = []
            for m in re.finditer(r"\\(begin|end)\{([^{}]+)\}", body):
                if m.group(1) == "begin":
                    stack.append(m.group(2))
                else:
                    self.assertTrue(stack, f"Unmatched end in {path.name}: {m.group(2)}")
                    self.assertEqual(stack.pop(), m.group(2), f"Environment nesting in {path.name}")
            self.assertEqual(stack, [], f"Open environments in {path.name}: {stack!r}")
            self.assertNotRegex(body, r"\\(?:mathbf|mathbb)\{1\}_", f"Use chi_A in {path.name}")

    def test_gmt_polish_varifold_and_named_theorems(self):
        paths = imported_sources(ROOT / "books/pl/geometric_measure_theory.tex", "../../chapters/pl/geometric_measure_theory/")
        for path in paths:
            body = without_comments(path.read_text(encoding="utf-8"))
            self.assertNotRegex(body, r"(?i)waryfold", path.name)
            self.assertNotRegex(body, r"\\(?:chapter|section|subsection)\*?[\[{]Gauss(?:--|–|-)Green", path.name)
            self.assertNotRegex(body, r"\\(?:chapter|section|subsection)\*?[\[{]Regularność Allarda", path.name)
        chapter23 = next(path for path in paths if path.name.startswith("23-"))
        self.assertIn(r"[Wzór Gaussa--Greena i izoperymetria]", chapter23.read_text(encoding="utf-8"))
        chapter29 = next(path for path in paths if path.name.startswith("29-"))
        self.assertIn("Warifoldy", chapter29.read_text(encoding="utf-8"))

    def test_gmt_title_has_no_duplicate_page_anchor(self):
        entry = (ROOT / "books/pl/geometric_measure_theory.tex").read_text(encoding="utf-8")
        self.assertIn("\\hypersetup{pageanchor=false}\n\\maketitle\n\\clearpage\n\\hypersetup{pageanchor=true}", entry)

    def test_gmt_test_objects_have_mathematical_names(self):
        paths = imported_sources(ROOT / "books/pl/geometric_measure_theory.tex", "../../chapters/pl/geometric_measure_theory/")
        for path in paths:
            body = without_comments(path.read_text(encoding="utf-8"))
            # Stable identifiers are not prose and must remain unchanged.
            body = re.sub(r"\\(?:label|ref|eqref|pageref|autoref|nameref|cref|Cref)\*?\{[^{}]+\}", "", body)
            body = re.sub(r"\\hyperref\[[^\]]+\]", "", body)
            body = re.sub(r"\\atlasref\{[^{}]+\}", "", body)
            self.assertNotRegex(body, r"(?i)\b(?:test|testy|testów|testem|testami|testach|testu|testom|teście)\b", path.name)
        chapter23 = next(path for path in paths if path.name.startswith("23-"))
        chapter27 = next(path for path in paths if path.name.startswith("27-"))
        chapter30 = next(path for path in paths if path.name.startswith("30-"))
        self.assertIn("Lipschitzowskie pola testowe", chapter23.read_text(encoding="utf-8"))
        self.assertIn("oszacowanie na formach testowych", chapter27.read_text(encoding="utf-8"))
        self.assertIn("Promieniste pole testowe", chapter30.read_text(encoding="utf-8"))

    def test_gmt_hausdorff_am2_thematic_reference(self):
        target = next((ROOT / "chapters/pl/mathematical_analysis_ii").glob("34-*.tex"))
        source = next((ROOT / "chapters/pl/geometric_measure_theory").glob("04-*.tex"))
        self.assertIn(r"\label{ma2:ch:hausdorff-integration}", target.read_text(encoding="utf-8"))
        self.assertIn(r"\atlasref{AM2-34::ma2:ch:hausdorff-integration}", source.read_text(encoding="utf-8"))
        self.assertIn("nie zależnością dowodową", source.read_text(encoding="utf-8"))

    def test_chapter_15_cross_dependencies(self):
        sources = corpus()
        chapter_14 = next(body for path, body in sources.items() if path.name.startswith("14-"))
        chapter_15 = next(body for path, body in sources.items() if path.name.startswith("15-"))
        labels_14 = set(re.findall(r"\\label\{([^{}]+)\}", chapter_14))
        labels_15 = set(re.findall(r"\\label\{([^{}]+)\}", chapter_15))
        refs_15 = set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}", chapter_15))
        expected = {"ch:przestrzenie-lp", "thm:holder-14", "thm:riesz-fischer-14", "thm:cc-dense-lp-14"}
        self.assertEqual(refs_15 - labels_15, expected)
        self.assertTrue(expected.issubset(labels_14))
        self.assertEqual(len(labels_15), 17)


if __name__ == "__main__":
    unittest.main()
