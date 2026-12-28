"""Regression gate for the 30 complete, independently reviewed RGA sources."""
from pathlib import Path
import re, json, unittest
ROOT=Path(__file__).resolve().parents[2]

class RGACompleteness(unittest.TestCase):
    def test_chapter_sources(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='real_analytic_geometry')
        self.assertEqual(len(book['chapters']),30)
        for i,p in enumerate(book['chapters'],1):
            with self.subTest(chapter=i):
                source=(ROOT/p).read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(len(re.findall(r'\\chapter\{',source)),1)
                self.assertGreater(len(re.findall(r'\\begin\{proof\}',source)),0)
                self.assertEqual(source.count(r'\begin{proof}'),source.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',source))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',source))
                self.assertTrue(list((ROOT/'audits/real_analytic_geometry').glob(f'*-RGA-{i:02}-*')))
