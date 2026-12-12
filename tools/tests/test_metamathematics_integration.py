"""Integration regression for the complete MMT book, including chapters 23–31.

These are structural checks, not formal proofs of the mathematics.
"""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SUBJECTS = ("logic_and_set_theory", "model_theory", "metamathematics")
ORDER = (16, 17, 23, 24, 25, 18, 26, 27, 19, 20, 21, 22, 28, 29, 30, 31)
LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")
INPUT = re.compile(r"\\input\{\.\./\.\./([^}]+)\}")
EXTERNAL = re.compile(r"\\externaldocument\{([^}]+)\}")


def uncomment(source):
    return re.sub(r"(?<!\\)%[^\n]*", "", source)


class TestMetamathematicsIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        cls.books = {b["id"]: b for b in catalog["books"] if b["id"] in SUBJECTS}
        cls.sources = {
            subject: {
                path: uncomment((ROOT / path).read_text(encoding="utf-8"))
                for path in cls.books[subject]["chapters"]
            }
            for subject in SUBJECTS
        }
        cls.entrypoints = {
            subject: (ROOT / cls.books[subject]["entrypoint"]).read_text(encoding="utf-8")
            for subject in SUBJECTS
        }
        cls.owners = {}
        for subject, sources in cls.sources.items():
            for path, source in sources.items():
                for label in LABEL.findall(source):
                    cls.owners.setdefault(label, []).append((subject, path))

    def test_registered_mmt_chapters_match_book_and_disk(self):
        meta = self.books["metamathematics"]
        chapters = meta["chapters"]
        self.assertEqual(len(chapters), len(set(chapters)))
        self.assertEqual(tuple(int(Path(p).name.split("-", 1)[0]) for p in chapters), ORDER)
        self.assertEqual(INPUT.findall(uncomment(self.entrypoints["metamathematics"])), chapters)
        disk = {p.relative_to(ROOT).as_posix()
                for p in (ROOT / "chapters/pl/metamathematics").glob("*.tex")}
        self.assertEqual(set(chapters), disk)

    def test_all_mmt_labels_and_references_resolve(self):
        sources = self.sources["metamathematics"]
        own = [label for source in sources.values() for label in LABEL.findall(source)]
        refs = [ref for source in sources.values() for ref in REF.findall(source)]
        self.assertGreaterEqual(len(own), 252)
        self.assertGreaterEqual(len(refs), 420)
        self.assertEqual(len(own), len(set(own)))
        imported = set(EXTERNAL.findall(uncomment(self.entrypoints["metamathematics"])))
        for ref in refs:
            with self.subTest(ref=ref):
                owners = self.owners.get(ref, [])
                self.assertEqual(len(owners), 1, (ref, owners))
                self.assertIn(owners[0][0], {"metamathematics"} | imported)
        for label in own:
            self.assertEqual(len(self.owners[label]), 1, (label, self.owners[label]))

    def test_cross_book_references_to_mmt_are_imported(self):
        own = {label for source in self.sources["metamathematics"].values()
               for label in LABEL.findall(source)}
        for subject in ("logic_and_set_theory", "model_theory"):
            imports = set(EXTERNAL.findall(uncomment(self.entrypoints[subject])))
            for path, source in self.sources[subject].items():
                for ref in set(REF.findall(source)) & own:
                    with self.subTest(path=path, ref=ref):
                        self.assertEqual(len(self.owners[ref]), 1)
                        self.assertIn("metamathematics", imports)

    def test_environment_balance_and_no_unsolved_exercises(self):
        for path, source in self.sources["metamathematics"].items():
            with self.subTest(path=path):
                stack = []
                for action, env in ENV.findall(source):
                    if action == "begin":
                        stack.append(env)
                    else:
                        self.assertTrue(stack, (path, env))
                        self.assertEqual(stack.pop(), env)
                self.assertFalse(stack)
                self.assertNotRegex(source, r"\\begin\{(?:cwiczenie|zadanie)\}")
                self.assertNotRegex(source, r"\\(?:sub)*section\*?\{(?:Ćwiczenia|Zadania)")

    def test_portable_atlas_preamble_matches_book(self):
        canonical = self.entrypoints["metamathematics"].split(r"\begin{document}", 1)[0]
        # Standalone chapter rendering does not import book-level AUX files.
        canonical = re.sub(r"^\\externaldocument\{[^}]+\}\n", "", canonical, flags=re.M)
        portable = (ROOT / "application/config/preambles/MMT.tex").read_text(encoding="utf-8")
        self.assertEqual(canonical.strip(), portable.strip())


if __name__ == "__main__":
    unittest.main()
