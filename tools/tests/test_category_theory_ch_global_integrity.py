"""Static integrity checks for the complete CAT book (not a semantic proof)."""
from collections import defaultdict
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "books/pl/category_theory.tex"
CHAPTERS = ROOT / "chapters/pl/category_theory"

# Match literal references; atlasref deliberately targets the external Atlas.
INPUT = re.compile(r"\\input\s*\{([^{}]+)\}")
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref|nameref)\*?\s*\{([^{}]+)\}|\\hyperref\s*\[([^\[\]]+)\]")
ENV = re.compile(r"\\(begin|end)\s*\{([^{}]+)\}")


def uncomment(line):
    """Remove a TeX comment unless the percent sign is escaped."""
    for match in re.finditer("%", line):
        i = match.start() - 1
        while i >= 0 and line[i] == "\\":
            i -= 1
        if (match.start() - 1 - i) % 2 == 0:
            return line[:match.start()]
    return line


def source(path):
    return "\n".join(uncomment(line) for line in path.read_text(encoding="utf-8").splitlines())


def chapter_paths():
    return [(BOOK.parent / name).resolve() for name in INPUT.findall(source(BOOK))]


def locations(pattern, path):
    for number, line in enumerate(source(path).splitlines(), 1):
        for match in pattern.finditer(line):
            yield next(group for group in match.groups() if group is not None), f"{path.relative_to(ROOT)}:{number}"


class CategoryTheoryGlobalIntegrity(unittest.TestCase):
    def test_book_includes_each_chapter_once_in_order(self):
        paths = chapter_paths()
        self.assertEqual(len(paths), len(set(paths)), "Repeated input")
        self.assertTrue(all(path.is_file() for path in paths), "Missing input")
        self.assertEqual(set(paths), set(CHAPTERS.glob("[0-9][0-9]-*.tex")))
        numbers = [int(path.name.split("-", 1)[0]) for path in paths]
        self.assertEqual(numbers, list(range(len(numbers))))

    def test_global_labels_and_references(self):
        paths = [BOOK, *chapter_paths()]
        labels = defaultdict(list)
        references = []
        for path in paths:
            for label, location in locations(LABEL, path):
                labels[label].append(location)
            references.extend(locations(REF, path))
        duplicates = {label: places for label, places in labels.items() if len(places) > 1}
        missing = [(label, place) for label, place in references if label not in labels]
        self.assertFalse(duplicates or missing, f"Duplicate labels: {duplicates}\nMissing references: {missing}")

    def test_environment_balance(self):
        for path in [BOOK, *chapter_paths()]:
            with self.subTest(path=path.name):
                stack = []
                for command, name in ENV.findall(source(path)):
                    if command == "begin":
                        stack.append(name)
                    else:
                        self.assertTrue(stack, f"Unexpected end: {name}")
                        self.assertEqual(stack.pop(), name)
                self.assertFalse(stack, f"Unclosed environments: {stack}")


if __name__ == "__main__":
    unittest.main()
