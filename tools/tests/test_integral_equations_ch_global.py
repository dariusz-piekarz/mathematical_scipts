"""RC source identity, scoped audit evidence, regression inventory."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan
from ani_surname_checks import masking_surnames

class RCCompleteness(unittest.TestCase):
    def test_chapter_sources_and_global_evidence(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='integral_equations')
        audit=ROOT/'audits/integral_equations'
        g=json.loads((audit/'2027-01-02-RC-globalna-macierz.json').read_text(encoding='utf-8'))
        rows={row['chapter']:row for row in g['chapters']}
        self.assertEqual(len(book['chapters']),33)
        self.assertEqual(set(rows),{f'RC-{i:02}' for i in range(1,33)})
        self.assertEqual((g['proofs'],g['examples'],g['units'],g['references'],g['regressions']),(171,66,265,349,859117))
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                f=ROOT/p; s=f.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(f.read_bytes(),(ROOT/'drafts/pl/integral_equations'/f.name).read_bytes())
                blob=subprocess.check_output(['git','hash-object',str(f)],cwd=ROOT,text=True).strip()
                if i==0:
                    self.assertEqual(s.count(r'\chapter*{'),1)
                    self.assertEqual(blob,g['introduction']['blob'])
                else:
                    self.assertEqual(len(re.findall(r'\\chapter(?:\[[^]]*\])?\{',s)),1)
                    self.assertGreater(s.count(r'\begin{proof}'),0)
                    row=rows[f'RC-{i:02}']
                    self.assertEqual(row['blob'],blob)
                    self.assertEqual(row['proofs'],s.count(r'\begin{proof}'))
                    self.assertEqual(row['examples'],s.count(r'\begin{przyklad}'))
                    for dependency,h in row['dependencies'].items():
                        self.assertEqual(subprocess.check_output(['git','hash-object',dependency],cwd=ROOT,text=True).strip(),h,dependency)
                    for gate in ('dg01','e3','s3','r3','second_review'):self.assertEqual(row[gate],'PASS')
                self.assertEqual(s.count(r'\begin{proof}'),s.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',s))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',s))
                self.assertFalse(context_scan(s,p))
                self.assertFalse(masking_surnames(s), p)
                self.assertNotRegex(s,r'\b(?:jest Hilbertem|w Hilbercie|jest Banachem|w Banachu)\b')
    def test_second_review_and_figures(self):
        audit=ROOT/'audits/integral_equations'
        for part in ('01-08','09-16','17-24','25-30'):
            self.assertTrue((audit/f'2027-01-02-RC-sceptyczny-{part}.md').is_file())
        for i in (31,32):
            self.assertIn('drugie przejście' if i==31 else 'niezależne przejście', (audit/f'2027-01-02-RC-{i}-audyt.md').read_text(encoding='utf-8'))
        figs=sum(p.read_text(encoding='utf-8').count(r'\begin{figure}') for p in (ROOT/'chapters/pl/integral_equations').glob('*.tex'))
        self.assertEqual(figs,5)
    def test_regression_coverage(self):
        files=sorted(int(re.search(r'rc-(\d{2})-regression.py',p.name)[1]) for p in (ROOT/'audits/integral_equations').glob('*-regression.py'))
        self.assertEqual(files,list(range(1,33)))

if __name__=='__main__':unittest.main()
