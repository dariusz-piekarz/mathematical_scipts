"""Full-source and exact audit identity gate for TL-00 through TL-30."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan

class TLCompleteness(unittest.TestCase):
    def test_chapter_sources(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='elementary_number_theory')
        self.assertEqual(len(book['chapters']),31)
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                file=ROOT/p
                source=file.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(file.read_bytes(),(ROOT/'drafts/pl/elementary_number_theory'/file.name).read_bytes())
                if i==0:
                    self.assertEqual(source.count(r'\chapter*{'),1)
                else:
                    self.assertEqual(source.count(r'\chapter{'),1)
                    self.assertGreater(source.count(r'\begin{proof}'),0)
                self.assertEqual(source.count(r'\begin{proof}'),source.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',source))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',source))
                self.assertFalse(context_scan(source,p))
                self.assertFalse(re.search(r"\\(?:gcd|lcm)\b|\\(?:operatorname\*?|mathrm|text)\{(?:gcd|lcm|nwd|nww)\}",source))
                reports=list((ROOT/'audits/elementary_number_theory').glob(f'*-TL-{i:02}-*'))
                blob=subprocess.check_output(['git','hash-object',str(file)],cwd=ROOT,text=True).strip()
                self.assertTrue(any(blob in r.read_text(encoding='utf-8') for r in reports),(i,blob))
    def test_regression_coverage(self):
        files=sorted(p.name for p in (ROOT/'audits/elementary_number_theory').glob('tl-*-regression.py'))
        self.assertEqual([x.split('-')[1] for x in files],[f'{i:02}' for i in range(1,31)])

if __name__=='__main__':
    unittest.main()
