"""Regression coverage for the append-only AT catalogue scope."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_algebraic_topology_global import chapter_sequence_errors


class TopologyCatalogueScopeTests(unittest.TestCase):
    def make_catalogue(self, root, count):
        directory = root / "chapters/pl/algebraic_topology"
        directory.mkdir(parents=True)
        paths = []
        for i in range(count):
            path = directory / f"{i:02}-chapter.tex"
            path.touch()
            paths.append(path.relative_to(root).as_posix())
        return [p for p in paths if not Path(p).name.startswith("31-")] + [
            p for p in paths if Path(p).name.startswith("31-")
        ]

    def test_expanded_catalogues(self):
        for count in range(32, 38):
            with self.subTest(count=count), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.assertEqual(chapter_sequence_errors(root, self.make_catalogue(root, count)), [])

    def test_missing_historical_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertTrue(chapter_sequence_errors(root, self.make_catalogue(root, 31)))

    def test_missing_unlisted_duplicate_and_reordered(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paths = self.make_catalogue(root, 33)
            self.assertTrue(chapter_sequence_errors(root, paths[:-1]))
            self.assertTrue(chapter_sequence_errors(root, paths + [paths[-1]]))
            self.assertTrue(chapter_sequence_errors(root, paths[:31] + paths[31:][::-1]))
            (root / paths[-1]).unlink()
            self.assertTrue(chapter_sequence_errors(root, paths))

    def test_number_gap_with_consistent_disk(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paths = self.make_catalogue(root, 33)
            changed = paths[-2].replace("32-chapter", "34-chapter")
            (root / paths[-2]).rename(root / changed)
            self.assertTrue(chapter_sequence_errors(root, paths[:-2] + [changed, paths[-1]]))

    def test_appendix_cannot_precede_new_chapters(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paths = self.make_catalogue(root, 38)
            self.assertEqual(chapter_sequence_errors(root, paths), [])
            self.assertTrue(chapter_sequence_errors(root, sorted(paths)))
            self.assertTrue(chapter_sequence_errors(root, paths[:-1] + [paths[0]]))

    def test_wrong_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paths = self.make_catalogue(root, 33)
            self.assertTrue(chapter_sequence_errors(root, paths[:-1] + ["other/32-chapter.tex"]))

if __name__ == "__main__":
    unittest.main()
