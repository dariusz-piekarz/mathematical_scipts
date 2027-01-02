"""TA source identity, scoped audit evidence, regression inventory."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan
from ani_surname_checks import masking_surnames

class TACompleteness(unittest.TestCase):
    def test_chapter_sources_and_global_evidence(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='approximation_theory')
        audit=ROOT/'audits/approximation_theory'
        g=json.loads((audit/'2027-01-02-TA-globalna-macierz.json').read_text(encoding='utf-8'))
        rows={row['chapter']:row for row in g['chapters']}
        self.assertEqual(len(book['chapters']),27)
        self.assertEqual(set(rows),{f'TA-{i:02}' for i in range(1,27)})
        self.assertEqual((g['proofs'],g['examples'],g['units'],g['references'],g['regressions']),(189, 48, 281, 417, 935177))
        self.assertEqual(g['review'],'second_skeptical_review')
        self.assertEqual((g['figures'],g['numeric_regressions']),(20,413))
        for key in ('proofs','examples','units','references'):
            self.assertEqual(g[key],sum(r[key] for r in rows.values()))
        self.assertEqual(g['regressions'],sum(r['regression'] for r in rows.values()))
        self.assertEqual(g['numeric_regressions'],sum(r['numeric_regression'] for r in rows.values()))
        self.assertEqual(g['figures'],sum((ROOT/p).read_text(encoding='utf-8').count(r'\begin{figure}') for p in book['chapters']))
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                f=ROOT/p; s=f.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(f.read_bytes(),(ROOT/'drafts/pl/approximation_theory'/f.name).read_bytes())
                blob=subprocess.check_output(['git','hash-object',str(f)],cwd=ROOT,text=True).strip()
                if i==0:
                    self.assertEqual(s.count(r'\chapter*{'),1)
                    self.assertEqual(blob,g['introduction']['blob'])
                else:
                    self.assertEqual(len(re.findall(r'\\chapter(?:\[[^]]*\])?\{',s)),1)
                    self.assertGreater(s.count(r'\begin{proof}'),0)
                    row=rows[f'TA-{i:02}']
                    self.assertTrue((ROOT/row['second_review']).is_file())
                    self.assertEqual(row['blob'],blob)
                    self.assertEqual(row['proofs'],s.count(r'\begin{proof}'))
                    self.assertEqual(row['examples'],s.count(r'\begin{przyklad}'))
                    for dependency,h in row['dependencies'].items():
                        self.assertEqual(subprocess.check_output(['git','hash-object',dependency],cwd=ROOT,text=True).strip(),h,dependency)
                    for gate in ('dg01','e3','s3','r3'):self.assertEqual(row[gate],'PASS')
                self.assertEqual(s.count(r'\begin{proof}'),s.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',s))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',s))
                self.assertFalse(context_scan(s,p))
                self.assertFalse(masking_surnames(s), p)
                self.assertNotRegex(s,r'\b(?:jest Hilbertem|w Hilbercie|jest Banachem|w Banachu)\b')
    def test_regression_coverage(self):
        files=sorted(int(re.search(r'ta-(\d{2})-regression.py',p.name)[1]) for p in (ROOT/'audits/approximation_theory').glob('*-regression.py'))
        self.assertEqual(files,list(range(1,27)))

if __name__=='__main__':unittest.main()
